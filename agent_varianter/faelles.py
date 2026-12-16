"""Det, der er ens for alle fire varianter af agenten. Kun frameworket må være forskelligt.

Hver variant har funktionen   async def svar(spoergsmaal, trace_id=None) -> AgentSvar
og kan prøves alene:          docker compose exec app python -m agent_varianter.egen "Min skærm er sort"

trace_id sendes til MCP-serveren (X-Trace-Id), så søgningerne logges med samme id som svaret.
"""

import asyncio
import importlib
import json
import os
import re
import sys
import uuid
from pathlib import Path

from pydantic import BaseModel

from chatbot_backend.server import nummerer_kilder
from chatbot_backend.tilstande import TILSTANDE
from faelles import logning as logdb
from faelles.konfiguration import hemmeligheder

# Samme model, prompt, værktøjer og grænser i alle varianter
MODEL = "claude-haiku-5-5"                      # via Anthropic API'en
SYSTEMPROMPT = TILSTANDE["help_desk"]["prompt"]  # den samme tekst, som chatten bruger i tilstanden Help desk
VAERKTOEJER = ["soeg_helpdesk_sager", "soeg_iso_procedurer"]  # kun de to MCP-værktøjer
MAKS_VAERKTOEJSKALD = 5
MAKS_TOKENS = 2000
TEMPERATUR = None  # Haiku 5.5 understøtter ikke temperatur, så ingen af varianterne sætter den

# Den samme MCP-server og den samme søgning som eval-kørslerne (hybrid + reranker)
MCP_URL = "http://localhost:7862/mcp"
SOEGEMETODE = "hybrid"
RERANKER = "qwen3-reranker-0.6b"

# Modulet for hver værdi af "orkestrering" i settings.py
MODULER = {"egen": "egen", "pydantic_ai": "pydantic_ai_agent", "claude_agent_sdk": "claude_agent_sdk_agent",
           "ms_agent_framework": "ms_agent_framework_agent"}
PRIS_IND, PRIS_UD = 0.10, 0.50  # dollar pr. million tokens for Claude Haiku 5.5, samme formel for alle varianter

KILDE_LINJE = re.compile(r"^\[\d+\] Kilde: (.+)$", re.MULTILINE)  # som i MCP-serverens søgeresultat


def anthropic_noegle():
    """Fra .env, uanset "secrets" i settings.py (valgt 16-12-2026: nøglen ligger ikke i Key Vault)."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY mangler i .env")
    return os.environ["ANTHROPIC_API_KEY"]


def mcp_headers(trace_id):
    return {"Authorization": f"Bearer {hemmeligheder.MCP_TOKEN}", "X-Trace-Id": trace_id,
            "X-Soegemetode": SOEGEMETODE, "X-Reranker": RERANKER}


def ny_trace_id():
    return uuid.uuid4().hex[:10]


class Vaerktoejskald(BaseModel):
    navn: str
    argumenter: dict
    resultat: str


class AgentSvar(BaseModel):
    """Det, alle varianter returnerer."""
    svar: str
    kilder: list[str]          # kilderne, værktøjerne fandt, i den rækkefølge de kom
    vaerktoejskald: int
    tokens_ind: int
    tokens_ud: int
    sekunder: float
    kald: list[Vaerktoejskald] = []  # hvert værktøjskald med resultat (dommeren skal bruge dem)


class Kildenumre:
    """Fortløbende kildenumre på tværs af søgninger i ét svar, som i min egen løkke. Uden den starter hver søgning
    forfra ved [1], og så kan [1] i svaret betyde to forskellige sager. Én pr. svar."""

    def __init__(self):
        self.kilder = {}

    def __call__(self, tekst):
        return nummerer_kilder(tekst, self.kilder)


def pris(r):
    return (r.tokens_ind * PRIS_IND + r.tokens_ud * PRIS_UD) / 1e6


async def svar_i_chat(variant, spoergsmaal, spor):
    """Til chatten (settings.py: orkestrering). Svarer med varianten og skriver værktøjskaldene og summerne i
    chattens trace, så Log, online evals og dommeren virker som med min egen løkke. Returnerer (svar, {nr: kilde})."""
    r = await importlib.import_module(f"agent_varianter.{MODULER[variant]}").svar(spoergsmaal, spor.id)
    for k in r.kald:
        nr = spor.naeste_nr()
        logdb.log_vaerktoejskald(spor.id, nr, nr, None, k.navn, k.argumenter, k.resultat, True, False)
    spor.vaerktoejskald, spor.tokens_ind, spor.tokens_ud, spor.pris_usd = r.vaerktoejskald, r.tokens_ind, r.tokens_ud, pris(r)
    return r.svar, {i: navn.replace(".md", "") for i, navn in enumerate(r.kilder, 1)}


def kilder_i(kald):
    """Kildenavnene i værktøjernes resultater, uden dubletter."""
    navne = [navn.strip() for k in kald for navn in KILDE_LINJE.findall(k.resultat)]
    return list(dict.fromkeys(navne))


def spoergsmaal(datasaet="helpdesk-v0.2", antal=20):
    """De første spørgsmål i dev-sættet, hvor systemet skal svare: [(testcase-id, spørgsmål)]. Aldrig testsættet."""
    sti = Path(__file__).resolve().parent.parent / "evals" / "datasaet" / f"{datasaet}.jsonl"
    cases = [json.loads(linje) for linje in sti.read_text(encoding="utf-8").splitlines()]
    return [(c["id"], c["input"]["question"]) for c in cases
            if c["split"] == "dev" and c["expected"]["behavior"] == "answer"][:antal]


def koer_fra_kommandolinje(svar_funktion):
    """python -m agent_varianter.<variant> "spørgsmål" (uden spørgsmål: det første i dev-sættet)."""
    tekst = sys.argv[1] if len(sys.argv) > 1 else spoergsmaal(antal=1)[0][1]
    resultat = asyncio.run(svar_funktion(tekst))
    print(resultat.model_dump_json(indent=2, exclude={"kald"}))
    for k in resultat.kald:
        print(f"  {k.navn}({json.dumps(k.argumenter, ensure_ascii=False)}) -> {len(k.resultat)} tegn")
