"""Hemmeligheder fra miljøvariabler.

Værdierne står i .env i projektmappen, og docker compose sætter dem i containeren (se README, "Kør i Docker").
Python-koden læser kun miljøet.
"""

import os


def kraev(*navne):
    """Stopper med en tydelig besked, hvis en af miljøvariablerne mangler. Kaldes ved opstart."""
    mangler = [navn for navn in navne if not os.environ.get(navn)]
    if mangler:
        raise SystemExit(
            f"Miljøvariablen {', '.join(mangler)} mangler. Skriv den i .env, og start med docker compose (se README)."
        )


class _Hemmeligheder:
    """hemmeligheder.OPENROUTER_API_KEY osv. Slås op i miljøet, når værdien bruges."""

    def __getattr__(self, navn):
        kraev(navn)
        return os.environ[navn]


hemmeligheder = _Hemmeligheder()
