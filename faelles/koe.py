"""Beskedkøen mellem chatbot-backenden og workerne. settings.py vælger: "koe": "lokal" = RabbitMQ i Docker.

Opsætningen oprettes af sig selv, første gang nogen sender eller lytter:

    exchange "rag" (topic) ──"svar.givet"──▶ kø "online-eval" ──▶ online_eval/worker.py
                                                │
                                                └─ efter 5 mislykkede forsøg ─▶ exchange "rag.dead" ─▶ kø "online-eval.dead"

- Afsenderen kender ikke modtageren. Den sender et event til exchangen, og køen er bundet til emnet "svar.givet".
  Vil en ny tjeneste også reagere på svar, får den bare sin egen kø bundet til samme emne.
- Beskeden indeholder kun trace-id'et ("claim check"). Selve svaret står i databasen, så beskederne er små.
- Køen er en quorum-kø: beskeder gemmes på disk og overlever en genstart, og RabbitMQ tæller leveringerne.
- At-least-once: en besked kan komme mere end én gang (fx hvis workeren går ned lige før den kvitterer).
  Derfor skal modtageren være idempotent. Se online_eval/worker.py.
"""

import json
import os
import time

import pika

EXCHANGE = "rag"
DEAD_EXCHANGE = "rag.dead"
KOEER = {"online-eval": "svar.givet"}  # kø -> emne, den lytter på
MAKS_FORSOEG = 5  # derefter flyttes beskeden til dead-letter-køen ("<kø>.dead")


def _forbindelse():
    kode = os.environ.get("RABBITMQ_KODE")
    if not kode:
        raise RuntimeError("RABBITMQ_KODE mangler i .env (se .env.example)")
    return pika.BlockingConnection(pika.ConnectionParameters(
        host=os.environ.get("RABBITMQ_VAERT", "rabbitmq"),
        credentials=pika.PlainCredentials("rag", kode),
        connection_attempts=3, retry_delay=2, heartbeat=600))


def _opsaet(kanal):
    """Exchanges og køer. Sikkert at kalde igen: findes de, sker der intet."""
    kanal.exchange_declare(EXCHANGE, "topic", durable=True)
    kanal.exchange_declare(DEAD_EXCHANGE, "topic", durable=True)
    for koe, emne in KOEER.items():
        kanal.queue_declare(koe, durable=True, arguments={
            "x-queue-type": "quorum",
            "x-dead-letter-exchange": DEAD_EXCHANGE,
            # Sikkerhedsnet: workeren flytter selv beskeden efter MAKS_FORSOEG. Går workeren ned midt i en besked
            # gang på gang (så den aldrig når at svare), gør RabbitMQ det her
            "x-delivery-limit": MAKS_FORSOEG * 2,
        })
        kanal.queue_bind(koe, EXCHANGE, routing_key=emne)
        kanal.queue_declare(f"{koe}.dead", durable=True, arguments={"x-queue-type": "quorum"})
        kanal.queue_bind(f"{koe}.dead", DEAD_EXCHANGE, routing_key=emne)


def send(emne, data, besked_id):
    """Sender et event og venter, til RabbitMQ har bekræftet, at det er gemt. Fejler kaldet, er beskeden ikke sendt.

    besked_id gør det muligt for modtageren at genkende en besked, der kommer to gange.
    """
    forbindelse = _forbindelse()
    try:
        kanal = forbindelse.channel()
        _opsaet(kanal)
        kanal.confirm_delivery()  # publisher confirms: basic_publish fejler, hvis RabbitMQ ikke tager imod den
        kanal.basic_publish(EXCHANGE, emne, json.dumps(data).encode(), pika.BasicProperties(
            message_id=besked_id, content_type="application/json", type=emne,
            delivery_mode=pika.DeliveryMode.Persistent, timestamp=int(time.time())), mandatory=True)
    finally:
        forbindelse.close()


def antal():
    """Antal beskeder, der venter i hver kø, inklusive dead-letter-køerne."""
    forbindelse = _forbindelse()
    try:
        kanal = forbindelse.channel()
        _opsaet(kanal)
        return {navn: kanal.queue_declare(navn, passive=True).method.message_count
                for koe in KOEER for navn in (koe, f"{koe}.dead")}
    finally:
        forbindelse.close()


def genkoer_dead(koe):
    """Redrive: flytter alle beskeder fra "<kø>.dead" tilbage i køen. Bruges, når fejlen er rettet. Returnerer antallet.

    Hver besked sendes igen som ny (forsøgene tælles forfra), og fjernes først fra dead-letter-køen, når RabbitMQ har
    bekræftet den nye. Går noget galt undervejs, kan en besked derfor komme to gange, men aldrig forsvinde.
    """
    forbindelse = _forbindelse()
    try:
        kanal = forbindelse.channel()
        _opsaet(kanal)
        kanal.confirm_delivery()
        flyttet = 0
        while True:
            metode, egenskaber, krop = kanal.basic_get(f"{koe}.dead")
            if metode is None:
                return flyttet
            kanal.basic_publish(EXCHANGE, KOEER[koe], krop, pika.BasicProperties(
                message_id=egenskaber.message_id, content_type=egenskaber.content_type, type=egenskaber.type,
                delivery_mode=pika.DeliveryMode.Persistent, timestamp=int(time.time())), mandatory=True)
            kanal.basic_ack(metode.delivery_tag)
            flyttet += 1
    finally:
        forbindelse.close()


def lyt(koe, behandl, log=print):
    """Henter beskeder fra køen én ad gangen og kalder behandl(data, besked_id, forsoeg).

    - behandl går godt: beskeden kvitteres (ack) og slettes fra køen.
    - behandl fejler: beskeden lægges tilbage efter en pause, der bliver længere for hvert forsøg (2, 4, 8 ... sek.).
    - Fejler den for MAKS_FORSOEG. gang, sendes den til dead-letter-køen, så den ikke blokerer resten.
    """
    forbindelse = _forbindelse()
    kanal = forbindelse.channel()
    _opsaet(kanal)
    kanal.basic_qos(prefetch_count=1)  # én ad gangen: en langsom dommer skal ikke hamstre beskeder

    def modtag(kanal, levering, egenskaber, krop):
        # Quorum-køer tæller, hvor mange gange beskeden er hentet før, i x-acquired-count. (x-delivery-count tæller
        # siden RabbitMQ 4.0 ikke en nack med requeue med, så den kan ikke bruges til at tælle forsøg)
        forsoeg = int((egenskaber.headers or {}).get("x-acquired-count", 0)) + 1
        try:
            behandl(json.loads(krop), egenskaber.message_id, forsoeg)
            kanal.basic_ack(levering.delivery_tag)
        except Exception as fejl:
            if forsoeg >= MAKS_FORSOEG:
                log(f"{egenskaber.message_id}: forsøg {forsoeg} fejlede ({fejl!r}). Flyttes til {koe}.dead")
                kanal.basic_nack(levering.delivery_tag, requeue=False)
            else:
                pause = min(2 ** forsoeg, 30)
                log(f"{egenskaber.message_id}: forsøg {forsoeg} fejlede ({fejl!r}). Prøver igen om {pause} sek.")
                time.sleep(pause)
                kanal.basic_nack(levering.delivery_tag, requeue=True)

    kanal.basic_consume(koe, modtag)
    log(f"Lytter på køen {koe!r} (emne {KOEER[koe]!r}). Stop med Ctrl+C")
    try:
        kanal.start_consuming()
    except KeyboardInterrupt:
        kanal.stop_consuming()
    finally:
        forbindelse.close()
