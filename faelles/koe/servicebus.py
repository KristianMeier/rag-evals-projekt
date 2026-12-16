"""Beskedkøen i Azure Service Bus (Basic). Bruges, når settings.py har "koe": "azure". Se faelles/koe/__init__.py.

Opsætningen oprettes i portalen (se infra/bicep/rag-projekt.bicep), ikke af koden:

    namespace <AZURE_SERVICEBUS_NAVN>.servicebus.windows.net
      └─ kø "online-eval"   (max delivery count 10, lock 5 min)
           └─ "online-eval/$DeadLetterQueue"   findes altid af sig selv, kan ikke slettes

Forskelle fra RabbitMQ, og hvad koden gør ved dem:
- Basic har ingen topics (kun køer). Afsenderen sender derfor direkte til de køer, der modtager emnet (KOEER). Med
  Standard (topics og subscriptions) kunne afsenderen sende til et topic uden at kende modtagerne, som i RabbitMQ.
- Basic har ingen duplicate detection. Det gør intet, for workeren er idempotent alligevel (at-least-once).
- Peek-lock: en modtaget besked er låst for andre i "lock duration". Den kvitteres med complete (slettes),
  abandon (lægges tilbage, delivery count + 1) eller dead_letter (flyttes til dead-letter-køen med en grund).
  Bliver dommeren længe om det, fornyer AutoLockRenewer låsen, så beskeden ikke leveres til en anden imens.
- Max delivery count på køen (10) er sikkerhedsnettet, ligesom x-delivery-limit i RabbitMQ: går workeren ned midt i
  en besked gang på gang, flytter Service Bus selv beskeden til dead-letter-køen.

Login: Microsoft Entra ID med DefaultAzureCredential ("az login" lokalt, managed identity i Azure), ingen SAS-nøgler.
Rollen "Azure Service Bus Data Owner" på namespacet: sende, modtage og læse antal beskeder (antal() bruger
administrations-API'et).
"""

import json
import os
import time

from .konstanter import KOEER, MAKS_FORSOEG, pause

NAVN = "Azure Service Bus"
_login = None


def _vaert():
    navn = os.environ.get("AZURE_SERVICEBUS_NAVN")
    if not navn:
        raise RuntimeError("AZURE_SERVICEBUS_NAVN mangler i .env. Det er navnet på namespacet, fx sb-mitprojekt-01")
    return f"{navn}.servicebus.windows.net"


def _credential():
    global _login
    if _login is None:
        from azure.identity import DefaultAzureCredential
        _login = DefaultAzureCredential(process_timeout=60)
    return _login


def _klient():
    from azure.servicebus import ServiceBusClient
    return ServiceBusClient(_vaert(), _credential())


def _besked(krop, besked_id, emne, content_type="application/json"):
    from azure.servicebus import ServiceBusMessage
    return ServiceBusMessage(krop, message_id=besked_id, content_type=content_type, subject=emne)


def send(emne, data, besked_id):
    """send_messages venter, til Service Bus har bekræftet, at beskeden er gemt (som publisher confirms)."""
    koeer = [koe for koe, e in KOEER.items() if e == emne]
    if not koeer:
        raise ValueError(f"Ingen kø modtager emnet {emne!r}")
    with _klient() as klient:
        for koe in koeer:
            with klient.get_queue_sender(koe) as afsender:
                afsender.send_messages(_besked(json.dumps(data), besked_id, emne))


def antal():
    from azure.servicebus.management import ServiceBusAdministrationClient

    with ServiceBusAdministrationClient(_vaert(), _credential()) as admin:
        tal = {}
        for koe in KOEER:
            p = admin.get_queue_runtime_properties(koe)
            tal[koe] = p.active_message_count
            tal[f"{koe}.dead"] = p.dead_letter_message_count
        return tal


def genkoer_dead(koe):
    """Redrive: hver besked sendes igen som ny og fjernes først fra dead-letter-køen bagefter (aldrig tabt, højst dobbelt)."""
    from azure.servicebus import ServiceBusSubQueue

    flyttet = 0
    with _klient() as klient, \
            klient.get_queue_receiver(koe, sub_queue=ServiceBusSubQueue.DEAD_LETTER) as modtager, \
            klient.get_queue_sender(koe) as afsender:
        while True:
            beskeder = modtager.receive_messages(max_message_count=20, max_wait_time=5)
            if not beskeder:
                return flyttet
            for b in beskeder:
                afsender.send_messages(_besked(str(b), b.message_id, b.subject or KOEER[koe],
                                               b.content_type or "application/json"))
                modtager.complete_message(b)
                flyttet += 1


def lyt(koe, behandl, log=print):
    from azure.servicebus import AutoLockRenewer

    with _klient() as klient, \
            klient.get_queue_receiver(koe, prefetch_count=0) as modtager, \
            AutoLockRenewer(max_lock_renewal_duration=600) as fornyer:
        log(f"Lytter på Service Bus-køen {koe!r} på {_vaert()}. Stop med Ctrl+C")
        try:
            for besked in modtager:  # venter på næste besked, én ad gangen
                fornyer.register(modtager, besked)
                # delivery_count er antal tidligere leveringer (0 første gang). Tælles op ved abandon og udløbet lås
                forsoeg = (besked.delivery_count or 0) + 1
                try:
                    behandl(json.loads(str(besked)), besked.message_id, forsoeg)
                    modtager.complete_message(besked)
                except Exception as fejl:
                    if forsoeg >= MAKS_FORSOEG:
                        log(f"{besked.message_id}: forsøg {forsoeg} fejlede ({fejl!r}). Flyttes til dead-letter-køen")
                        modtager.dead_letter_message(besked, reason="for mange forsøg",
                                                     error_description=repr(fejl)[:1000])
                    else:
                        log(f"{besked.message_id}: forsøg {forsoeg} fejlede ({fejl!r}). Prøver igen om {pause(forsoeg)} sek.")
                        time.sleep(pause(forsoeg))
                        modtager.abandon_message(besked)
        except KeyboardInterrupt:
            pass
