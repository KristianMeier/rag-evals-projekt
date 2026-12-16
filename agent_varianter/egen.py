"""Variant 1: min egen værktøjsløkke (chatbot_backend/server.py: besvar), bare med den fælles model.

Løkken er skrevet i hånden: hent værktøjerne fra MCP, spørg modellen, kald de værktøjer, den beder om, og giv
resultatet tilbage, indtil den svarer med tekst. Den bruger OpenAI-klienten, så her peger den på Anthropics
OpenAI-kompatible adresse i stedet for OpenRouter. Så er det samme model og samme udbyder som de andre varianter.

    docker compose exec app python -m agent_varianter.egen "Min skærm er sort"
"""

import time

from openai import AsyncOpenAI

from agent_varianter.faelles import (MAKS_TOKENS, MAKS_VAERKTOEJSKALD, MODEL, RERANKER, SOEGEMETODE, SYSTEMPROMPT,
                                     TEMPERATUR, VAERKTOEJER, AgentSvar, Vaerktoejskald, anthropic_noegle,
                                     kilder_i, koer_fra_kommandolinje, ny_trace_id)
from chatbot_backend.server import Spor, besvar

klient = AsyncOpenAI(base_url="https://api.anthropic.com/v1/", api_key=anthropic_noegle(), timeout=120)


async def svar(spoergsmaal: str, trace_id: str | None = None) -> AgentSvar:
    start = time.perf_counter()
    spor = Spor(trace_id or ny_trace_id(), log=False)  # log=False: sammenlign.py skriver tracet
    tilstand = {"prompt": SYSTEMPROMPT, "vaerktoejer": VAERKTOEJER}

    # Løkken tæller runder, ikke enkelte kald: én runde kan have flere værktøjskald
    tekst, _ = await besvar(spoergsmaal, tilstand, spor, SOEGEMETODE, RERANKER, maks_runder=MAKS_VAERKTOEJSKALD,
                            klient=klient, model=MODEL, temperatur=TEMPERATUR, maks_tokens=MAKS_TOKENS)

    kald = [Vaerktoejskald(**k) for k in spor.kald]
    return AgentSvar(svar=tekst or "", kilder=kilder_i(kald), vaerktoejskald=len(kald), tokens_ind=spor.tokens_ind,
                     tokens_ud=spor.tokens_ud, sekunder=round(time.perf_counter() - start, 1), kald=kald)


if __name__ == "__main__":
    koer_fra_kommandolinje(svar)
