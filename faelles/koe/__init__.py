"""Beskedkøen mellem chatbot-backenden og workerne. settings.py vælger, hvilken kø der bruges:

    "koe": "lokal"   RabbitMQ i Docker         (faelles/koe/rabbitmq.py)
    "koe": "azure"   Azure Service Bus, Basic  (faelles/koe/servicebus.py)

Resten af koden skriver bare koe.send(...) og koe.lyt(...) og ved ikke, hvilken kø der er bag. Begge udgaver opfører
sig ens udadtil:

    send(emne, data, besked_id)  sender et event og venter på kvittering fra køen (fejler kaldet, er det ikke sendt)
    lyt(koe, behandl, log)       kalder behandl(data, besked_id, forsoeg) for én besked ad gangen
                                 - går det godt: beskeden slettes
                                 - fejler det: prøves igen efter 2, 4, 8, 16 sek.
                                 - fejler det for MAKS_FORSOEG. gang: flyttes til dead-letter-køen
    antal()                      beskeder, der venter, i hver kø og dead-letter-kø
    genkoer_dead(koe)            redrive: flytter beskederne fra dead-letter-køen tilbage

Fælles for begge: at-least-once. En besked kan komme mere end én gang, så modtageren skal være idempotent.
"""

from settings import BACKEND

from .konstanter import KOEER, MAKS_FORSOEG  # noqa: F401

if BACKEND["koe"] == "azure":
    from . import servicebus as _koe
else:
    from . import rabbitmq as _koe

NAVN = _koe.NAVN  # "RabbitMQ" eller "Azure Service Bus", til siden
send = _koe.send
lyt = _koe.lyt
antal = _koe.antal
genkoer_dead = _koe.genkoer_dead
