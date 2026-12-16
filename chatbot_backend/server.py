"""Chatbottens BACKEND-server: en API. Siden (Angular) ligger i frontend\\ og kalder den via /api.

    POST /api/spoerg              {"spoergsmaal": "...", "tilstand": "normal|iso|help_desk"}
                                  ->   {"svar": "...", "kilder": ["[1] ...", ...], "id": "<trace-id>"}
    GET  /api/tilstande           tilstandene til dropdown'en
    GET  /api/oversigt            tal til forsiden af loggen
    GET  /api/traces              de seneste spørgsmål          GET /api/traces/<id>   ét spørgsmål med alle trin
    GET  /api/soegninger          de seneste søgninger i MCP-serveren med træf
    GET  /api/indlaesninger       indlæsningerne af data
    GET  /api/eval/koersler       eval-kørsler med gennemsnit   GET /api/eval/koersler/<id>   én kørsel med alle scores
    GET  /api/koe                 beskedkøen: ventende beskeder og online evals   POST /api/koe/genkoer   redrive

Tilstanden (dropdown'en på siden) bestemmer systemprompt og hvilke MCP-værktøjer modellen må bruge.
Se tilstande.py. "normal" har ingen værktøjer og går direkte til modellen.

Svarene får den ikke fra databasen. Al søgning går via MCP-serveren, præcis som i OpenWebUI:
    1. Henter værktøjerne fra MCP-serveren (list_tools) og beholder dem, tilstanden tillader
    2. Sender spørgsmål + værktøjer til sprogmodellen (qwen 4 via OpenRouter)
    3. Hvis modellen beder om et værktøj, kaldes det på MCP-serveren (call_tool),
       og resultatet sendes tilbage til modellen
    4. Gentages, indtil modellen svarer med tekst

Databasen bruges kun til loggen: hvert spørgsmål er et "trace" med et trin for hvert modelkald og
værktøjskald (tabellerne traces og trace_trin). MCP-serveren logger selv sine søgninger med samme id.

Start: docker compose up --build  (start_alle.py starter denne server på port 7865 og MCP-serveren)
"""

import asyncio
import hashlib
import json
import random
import re
import time
import traceback
import uuid
from typing import Literal

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

from chatbot_backend.tilstande import STANDARD, TILSTANDE
from evals.statistik import bootstrap_ki, parret
from faelles import koe
from faelles import logning as logdb
from faelles import soegning
from faelles.db import forbind
from faelles.konfiguration import hemmeligheder, kraev
from faelles.llm import EMBED_MODEL
from faelles.logning import logning
from settings import BACKEND, ONLINE_EVAL_ANDEL

PORT = 7865
MCP_URL = "http://localhost:7862/mcp"  # MCP-serveren kører i samme container
CHAT_MODEL = "qwen/qwen4-35b-a3b"  # navnet som det står hos OpenRouter
TEMPERATUR = 0.1
MAKS_RUNDER = 3  # højst så mange værktøjsrunder pr. spørgsmål

# Linjerne "[1] Kilde: filnavn – overskrift" i søgeresultatet fra MCP-serveren
KILDE_LINJE = re.compile(r"^\[(\d+)\] Kilde: (.+)$", re.MULTILINE)
HENVISNING = re.compile(r"\[(\d+)\]")

kraev("OPENROUTER_API_KEY", "MCP_TOKEN")

# Et kald, der hænger hos OpenRouter, afbrydes efter 60 sek. og prøves igen (højst 2 gange)
chat_client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1", api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=60, max_retries=2
)

app = FastAPI(title="ISO 42001 og help desk – chatbot-backend", docs_url=None, redoc_url=None)


class Spoergsmaal(BaseModel):
    """Det, siden (eller en eval-kørsel) sender."""

    spoergsmaal: str
    tilstand: str = STANDARD
    kilde: str = "chat"  # "eval", når spørgsmålet kommer fra en testkørsel
    eval_koersel_id: int | None = None
    testcase_id: str | None = None
    soegemetode: str = soegning.STANDARD_METODE  # vektor | hybrid
    reranker: str | None = None                   # None = ingen; ellers en nøgle i soegning.RERANKERE


class Spor:
    """Ét trace: id'et, rækkefølgen af trinene og summerne for hele spørgsmålet."""

    def __init__(self, trace_id, log=True):
        self.id = trace_id
        self.log = log    # False: skriv ikke trinene i databasen (agent_varianter/egen.py gør det selv)
        self.kald = []    # værktøjskaldene med resultat, til agent_varianter/egen.py
        self.nr = 0
        self.modelkald = 0
        self.vaerktoejskald = 0
        self.tokens_ind = 0
        self.tokens_ud = 0
        self.pris_usd = 0.0

    def naeste_nr(self):
        self.nr += 1
        return self.nr


def mcp_til_openai(vaerktoej):
    """Oversætter et MCP-værktøj til OpenAI's 'tools'-format. Begge bruger JSON Schema til parametrene."""
    return {
        "type": "function",
        "function": {
            "name": vaerktoej.name,
            "description": vaerktoej.description or "",
            "parameters": vaerktoej.input_schema,
        },
    }


def nummerer_kilder(tekst, kilder):
    """Giver kilderne fortløbende numre på tværs af flere søgninger og gemmer dem i kilder {nr: navn}.

    Hver søgning starter forfra ved [1]. Uden omnummerering ville to søgninger begge have en [1].
    """

    def ny(match):
        nr = len(kilder) + 1
        kilder[nr] = match.group(2).replace(".md", "")
        return f"[{nr}] Kilde: {match.group(2)}"

    return KILDE_LINJE.sub(ny, tekst)


def brugte_kilder(svar, kilder):
    """Kildelisten under svaret: de kilder, modellen henviser til. Henviser den ikke til nogen, vises alle."""
    brugte = sorted({int(nr) for nr in HENVISNING.findall(svar or "") if int(nr) in kilder})
    return [f"[{nr}] {kilder[nr]}" for nr in (brugte or kilder)]


async def spoerg_model(spor, runde, beskeder, vaerktoejer=None, klient=None, model=CHAT_MODEL,
                       temperatur=TEMPERATUR, maks_tokens=None):
    """Ét kald til sprogmodellen. Hele svaret, tokens og pris skrives som et trin i tracet.

    klient, model, temperatur og maks_tokens kan skiftes, så agent_varianter/egen.py kan køre samme løkke med en
    anden model. Standard er chattens: qwen via OpenRouter."""
    start = time.perf_counter()
    ekstra = {"tools": vaerktoejer} if vaerktoejer else {}
    if temperatur is not None:
        ekstra["temperature"] = temperatur
    if maks_tokens:
        ekstra["max_tokens"] = maks_tokens
    if klient is None:
        klient = chat_client
        ekstra["extra_body"] = {"usage": {"include": True}}  # OpenRouter sender så prisen med
    svar = await klient.chat.completions.create(model=model, messages=beskeder, **ekstra)
    besked = svar.choices[0].message
    brug = svar.usage
    pris = (brug.model_extra or {}).get("cost") if brug else None
    detaljer = getattr(brug, "completion_tokens_details", None)
    taenkning = (besked.model_extra or {}).get("reasoning") or (besked.model_extra or {}).get("reasoning_content")

    spor.modelkald += 1
    spor.tokens_ind += (brug.prompt_tokens or 0) if brug else 0
    spor.tokens_ud += (brug.completion_tokens or 0) if brug else 0
    spor.pris_usd += pris or 0.0
    if spor.log:
        logdb.log_modelkald(
            spor.id, spor.naeste_nr(), runde, ms=round((time.perf_counter() - start) * 1000),
            tekst=besked.content, taenkning=taenkning,
            vaerktoejskald=[
                {"navn": k.function.name, "argumenter": k.function.arguments} for k in (besked.tool_calls or [])
            ] or None,
            finish_reason=svar.choices[0].finish_reason,
            tokens_ind=brug.prompt_tokens if brug else None,
            tokens_ud=brug.completion_tokens if brug else None,
            tokens_taenkning=getattr(detaljer, "reasoning_tokens", None),
            pris_usd=pris,
        )
    return besked


async def besvar(spoergsmaal, tilstand, spor, soegemetode, reranker, maks_runder=MAKS_RUNDER, **model_valg):
    """Selve værktøjsløkken. Returnerer (svar, kilder {nr: navn}). model_valg går videre til spoerg_model."""
    beskeder = [
        {"role": "system", "content": tilstand["prompt"]},
        {"role": "user", "content": spoergsmaal},
    ]
    tilladte = tilstand["vaerktoejer"]

    # Ingen værktøjer (Normal model): spørg modellen direkte, uden MCP
    if not tilladte:
        besked = await spoerg_model(spor, 1, beskeder, **model_valg)
        return besked.content, {}

    # X-Trace-Id gør, at MCP-serveren logger søgningerne med samme id som dette trace
    # X-Soegemetode og X-Reranker bestemmer, hvordan MCP-værktøjerne søger
    headers = {"Authorization": f"Bearer {hemmeligheder.MCP_TOKEN}", "X-Trace-Id": spor.id,
               "X-Soegemetode": soegemetode, "X-Reranker": reranker or ""}
    async with httpx.AsyncClient(headers=headers, timeout=300) as http:
        async with streamable_http_client(MCP_URL, http_client=http) as (laes, skriv, *_):
            async with ClientSession(laes, skriv) as mcp:
                await mcp.initialize()

                # 1. Hent værktøjerne fra MCP-serveren, behold dem tilstanden tillader, og oversæt dem
                vaerktoejer = [
                    mcp_til_openai(v) for v in (await mcp.list_tools()).tools if v.name in tilladte
                ]
                kilder = {}
                tidligere = set()  # (værktøj, argumenter) for kald, der allerede er udført

                for runde in range(1, maks_runder + 1):
                    # 2. Spørg modellen. Den svarer enten med tekst eller med værktøjskald
                    besked = await spoerg_model(spor, runde, beskeder, vaerktoejer, **model_valg)
                    if not besked.tool_calls:
                        return besked.content, kilder  # 4. færdigt svar

                    # Modellens ønske om værktøjskald skal med i historikken
                    beskeder.append({
                        "role": "assistant",
                        "content": besked.content or "",
                        "tool_calls": [
                            {"id": k.id, "type": "function",
                             "function": {"name": k.function.name, "arguments": k.function.arguments}}
                            for k in besked.tool_calls
                        ],
                    })

                    # 3. Udfør hvert værktøjskald på MCP-serveren og giv resultatet tilbage
                    for k in besked.tool_calls:
                        start = time.perf_counter()
                        argumenter = json.loads(k.function.arguments or "{}")
                        noegle = (k.function.name, json.dumps(argumenter, sort_keys=True, ensure_ascii=False))
                        dublet = noegle in tidligere
                        if k.function.name not in tilladte:
                            tekst = f"Værktøjet {k.function.name} er ikke tilgængeligt her."
                        elif dublet:
                            # Modellen gentager af og til samme søgning. Den køres ikke igen, så kilderne ikke dubleres
                            tekst = "Denne søgning er allerede udført, og resultatet står ovenfor. Svar nu ud fra det."
                        else:
                            tidligere.add(noegle)
                            resultat = await mcp.call_tool(k.function.name, argumenter)
                            tekst = "\n".join(c.text for c in resultat.content if hasattr(c, "text"))
                            tekst = nummerer_kilder(tekst, kilder)
                        spor.vaerktoejskald += 1
                        spor.kald.append({"navn": k.function.name, "argumenter": argumenter, "resultat": tekst})
                        if spor.log:
                            logdb.log_vaerktoejskald(
                                spor.id, spor.naeste_nr(), runde, ms=round((time.perf_counter() - start) * 1000),
                                vaerktoej=k.function.name, argumenter=argumenter, resultat=tekst,
                                tilladt=k.function.name in tilladte, dublet=dublet,
                            )
                        beskeder.append({"role": "tool", "tool_call_id": k.id, "content": tekst})

                # Modellen blev ved med at kalde værktøjer. Bed om et svar uden flere værktøjer
                besked = await spoerg_model(spor, "afsluttende", beskeder, **model_valg)
                return besked.content, kilder


_baggrund = set()  # referencer til opgaverne, så de ikke bliver ryddet op, før de er færdige


def _online_eval_status(trace_id, status, fejl=None):
    con = forbind()
    try:
        with con:
            con.execute("insert into online_evals (trace_id, status, fejl) values (?, ?, ?) on conflict (trace_id) "
                        "do update set status = excluded.status, fejl = excluded.fejl", (trace_id, status, fejl))
    finally:
        con.close()


def _bestil_online_eval(trace_id):
    """Sender eventet "svar.givet" til beskedkøen uden at brugeren venter. Fejler det, er svaret stadig gyldigt.

    Svaret får status "i_koe" i online_evals, før eventet sendes, så siden kan vise "i kø" med det samme. Fejler
    afsendelsen, får det status "ikke_sendt" og bliver ikke bedømt. Går backenden ned imellem de to skridt, står det
    som "i_koe" for altid. Det løser en outbox: gem eventet i samme transaktion som svaret, og lad en anden proces
    sende det og markere det som sendt (det er "dual write"-problemet: database og kø kan ikke opdateres atomart).
    """
    _online_eval_status(trace_id, "i_koe")

    async def kør():
        try:
            await asyncio.to_thread(koe.send, "svar.givet", {"trace_id": trace_id}, trace_id)
        except Exception as fejl:
            logning(f"Kunne ikke sende svar.givet [{trace_id}] til {koe.NAVN}: {fejl!r}")
            _online_eval_status(trace_id, "ikke_sendt", f"{koe.NAVN}: {fejl!r}")

    opgave = asyncio.create_task(kør())
    _baggrund.add(opgave)
    opgave.add_done_callback(_baggrund.discard)


@app.post("/api/spoerg")
async def spoerg(data: Spoergsmaal):
    """Modtager et spørgsmål og sender svaret tilbage som JSON med trace-id'et."""
    spoergsmaal = data.spoergsmaal.strip()
    if not spoergsmaal:
        return JSONResponse({"svar": "Skriv et spørgsmål."}, status_code=400)
    navn = data.tilstand if data.tilstand in TILSTANDE else STANDARD
    tilstand = TILSTANDE[navn]
    if data.soegemetode not in soegning.METODER:
        return JSONResponse({"svar": f"Ukendt søgemetode {data.soegemetode!r}."}, status_code=400)
    if data.reranker and data.reranker not in soegning.RERANKERE:
        return JSONResponse({"svar": f"Ukendt reranker {data.reranker!r}."}, status_code=400)
    # Uden værktøjer søges der ikke, så søgevalgene gemmes ikke (de ville være misvisende)
    soegemetode = data.soegemetode if tilstand["vaerktoejer"] else None
    reranker = (data.reranker or None) if tilstand["vaerktoejer"] else None
    # settings.py: orkestrering. Kun chattens Help desk kan køre i et framework (agent_varianter/), med deres model og
    # søgning. Eval-kørsler bruger altid min egen løkke, så søgevalg og model i kørslens konfiguration passer
    variant = BACKEND["orkestrering"] if navn == "help_desk" and data.kilde == "chat" else "egen"
    model, temperatur = CHAT_MODEL, TEMPERATUR
    if variant != "egen":
        from agent_varianter import faelles as agent  # her, for agent_varianter importerer selv fra denne fil
        model, temperatur, soegemetode, reranker = agent.MODEL, None, agent.SOEGEMETODE, agent.RERANKER
    spor = Spor(uuid.uuid4().hex[:10])
    start_tid = time.time()

    logdb.start_trace(
        spor.id, data.kilde, navn, spoergsmaal, model, temperatur, tilstand["prompt"],
        prompt_hash=hashlib.sha256(tilstand["prompt"].encode()).hexdigest()[:12],
        embed_model=EMBED_MODEL if tilstand["vaerktoejer"] else None,
        eval_koersel_id=data.eval_koersel_id, testcase_id=data.testcase_id,
        soegemetode=soegemetode, reranker=reranker,
    )

    def afslut(status, **felter):
        logdb.afslut_trace(
            spor.id, status, ms_ialt=round((time.time() - start_tid) * 1000),
            antal_modelkald=spor.modelkald, antal_vaerktoejskald=spor.vaerktoejskald,
            tokens_ind=spor.tokens_ind, tokens_ud=spor.tokens_ud, pris_usd=spor.pris_usd, **felter,
        )

    try:
        if variant == "egen":
            svar, kilder = await besvar(spoergsmaal, tilstand, spor, soegemetode, reranker)
        else:
            svar, kilder = await agent.svar_i_chat(variant, spoergsmaal, spor)
    except Exception as fejl:
        logning(f"FEJL [{spor.id}] ({navn}) ved spørgsmål {spoergsmaal!r}: {fejl!r}\n{traceback.format_exc()}")
        afslut("fejl", fejl=f"{fejl!r}\n{traceback.format_exc()}")
        return JSONResponse(
            {"svar": "Der skete en fejl. Se tracet i loggen.", "kilder": [], "id": spor.id}, status_code=500
        )

    kildeliste = brugte_kilder(svar, kilder)
    afslut("ok", svar=svar, kilder=kildeliste)
    # Online eval: kun chattens svar med kilder (eval-kørsler har deres egen dommer). Sendes i baggrunden, så
    # brugeren ikke venter på køen
    if data.kilde == "chat" and tilstand["vaerktoejer"] and random.random() < ONLINE_EVAL_ANDEL:
        _bestil_online_eval(spor.id)
    logning(f"Spørgsmål [{spor.id}] ({navn}): {spoergsmaal!r} | {spor.vaerktoejskald} værktøjskald "
            f"| {time.time() - start_tid:.1f} sek.")
    return {"svar": svar, "kilder": kildeliste, "id": spor.id}


# -------------------------------------------------------------------------------------------------
# Læsning af loggen og eval-resultaterne (til frontenden). Almindelige def'er: FastAPI kører dem i
# en tråd, så de ikke blokerer spørgsmål, der er i gang.
# -------------------------------------------------------------------------------------------------

SOEGNINGER = """
    select * from soegninger
    {hvor}
    order by tid {orden}, id {orden}
    limit ?
"""


# SQLite har ikke egne typer til JSON og ja/nej, så de to slags kolonner oversættes her
JSON_KOLONNER = {"kilder", "konfiguration", "vaerktoejskald", "argumenter"}
JA_NEJ_KOLONNER = {"tilladt", "dublet"}


def hent(sql, parametre=()):
    """Kører en select og returnerer rækkerne som dicts."""
    con = forbind()
    try:
        svar = con.execute(sql, parametre)
        kolonner = [k[0] for k in svar.description]
        raekker = [dict(zip(kolonner, r)) for r in svar.fetchall()]
    finally:
        con.close()
    for r in raekker:
        for k, v in r.items():
            if v is not None and k in JSON_KOLONNER:
                r[k] = json.loads(v)
            elif v is not None and k in JA_NEJ_KOLONNER:
                r[k] = bool(v)
    return raekker


def liste(vaerdier):
    """En Python-liste til SQL: where x in (select value from json_each(?))"""
    return json.dumps(list(vaerdier))


def hent_soegninger(hvor, orden, parametre):
    """Søgninger, hver med sine træf i rækkefølge."""
    raekker = hent(SOEGNINGER.format(hvor=hvor, orden=orden), parametre)
    traef = {s["id"]: [] for s in raekker}
    # Dokumentets version: den, der var indlæst, da der blev søgt. Help desk-sager kommer fra CSV-filerne under ét
    for t in hent("select t.*, (select group_concat(v.version || ' (' || substr(v.aendret, 1, 10) || ', ' || v.kilde || ')', ', ') "
                  "from dokument_versioner v where v.indlaest <= s.tid and (v.erstattet is null or v.erstattet > s.tid) "
                  "and ((v.tabel = 'iso_procedure' and v.fil = t.kilde) or (v.tabel = 'helpdesk_sager' and t.kilde like 'INC%'))) "
                  "as dokument_version from soege_traef t join soegninger s on s.id = t.soegning_id "
                  "where t.soegning_id in (select value from json_each(?)) order by t.soegning_id, t.rang", (liste(traef),)):
        traef[t["soegning_id"]].append(t)
    return [{**s, "traef": traef[s["id"]]} for s in raekker]


@app.get("/api/tilstande")
def tilstande():
    return [{"id": noegle, "navn": t["navn"], "vaerktoejer": t["vaerktoejer"]} for noegle, t in TILSTANDE.items()]


@app.get("/api/soegevalg")
def soegevalg():
    """Valgene til chat-siden og eval-kørslerne."""
    return {
        "metoder": list(soegning.METODER), "standard_metode": soegning.STANDARD_METODE,
        "rerankere": [{"id": noegle, "model": model} for noegle, model in soegning.RERANKERE.items()],
        "hent": soegning.HENT,
    }


@app.get("/api/oversigt")
def oversigt():
    return {
        "chat_model": CHAT_MODEL,
        "embed_model": EMBED_MODEL,
        "traces": hent(
            "select count(*) as antal, count(*) filter (where status = 'fejl') as fejl, "
            "coalesce(sum(pris_usd), 0) as pris_usd, round(avg(ms_ialt)) as ms_gennemsnit from traces"
        )[0],
        "soegninger": hent("select count(*) as antal from soegninger")[0]["antal"],
        "indlaesninger": hent(
            "select tabel, tid, antal, frasorteret, embed_model from indlaesninger where id in "
            "(select max(id) from indlaesninger where fejl is null group by tabel) order by tabel"
        ),
        "data": hent(
            "select 'iso_procedure' as tabel, count(*) as antal from iso_procedure "
            "union all select 'helpdesk_sager', count(*) from helpdesk_sager"
        ),
    }


@app.get("/api/traces")
def traces(limit: int = 200, kilde: str | None = None, tilstand: str | None = None):
    return hent(
        "select t.*, o.status as online_status, o.faithfulness as online_faithfulness from ("
        "select id, tid, kilde, tilstand, spoergsmaal, status, ms_ialt, antal_modelkald, antal_vaerktoejskald, "
        "tokens_ind, tokens_ud, pris_usd, chat_model, prompt_hash, eval_koersel_id, testcase_id, "
        "soegemetode, reranker "
        "from traces where (? is null or kilde = ?) and (? is null or tilstand = ?) "
        "order by tid desc limit ?) t left join online_evals o on o.trace_id = t.id order by t.tid desc",
        (kilde, kilde, tilstand, tilstand, min(limit, 1000)),
    )


@app.get("/api/traces/{trace_id}")
def trace(trace_id: str):
    raekker = hent("select * from traces where id = ?", (trace_id,))
    if not raekker:
        raise HTTPException(404, f"Intet trace med id {trace_id}")
    return {
        **raekker[0],
        "trin": hent("select * from trace_trin where trace_id = ? order by nr", (trace_id,)),
        "soegninger": hent_soegninger("where trace_id = ?", "asc", (trace_id, 100)),
        "online_eval": next(iter(hent("select * from online_evals where trace_id = ?", (trace_id,))), None),
    }


@app.get("/api/koe")
def koe_status():
    """Beskedkøen: antal ventende beskeder (fra køen selv) og online evals (fra databasen)."""
    try:
        koeer, fejl = koe.antal(), None
    except Exception as e:
        koeer, fejl = None, f"{e!r}"
    return {
        "navn": koe.NAVN, "koeer": koeer, "fejl": fejl, "maks_forsoeg": koe.MAKS_FORSOEG,
        "andel": ONLINE_EVAL_ANDEL,
        "status": hent("select status, count(*) as antal, avg(faithfulness) as faithfulness, "
                       "sum(pris_usd) as pris_usd, sum(dubletter) as dubletter from online_evals group by status"),
        "seneste": hent("select o.*, t.spoergsmaal, t.tid from online_evals o join traces t on t.id = o.trace_id "
                        "order by o.modtaget desc limit 25"),
    }


@app.post("/api/koe/genkoer")
def koe_genkoer():
    """Redrive: flytter beskederne fra dead-letter-køen tilbage i køen (når fejlen er rettet)."""
    return {"flyttet": koe.genkoer_dead("online-eval")}


@app.get("/api/soegninger")
def soegninger(limit: int = 200):
    return hent_soegninger("", "desc", (min(limit, 1000),))


@app.get("/api/indlaesninger")
def indlaesninger():
    return hent("select * from indlaesninger order by tid desc limit 200")


def scores_pr_koersel(koersel_ids):
    """{kørsel-id: {scorer: {testcase-id: score}}}. Fejlede søgninger (score null) er ikke med."""
    ud = {}
    for r in hent("select koersel_id, scorer, testcase_id, score from eval_resultater "
                  "where koersel_id in (select value from json_each(?)) and score is not null", (liste(koersel_ids),)):
        ud.setdefault(r["koersel_id"], {}).setdefault(r["scorer"], {})[r["testcase_id"]] = r["score"]
    return ud


@app.get("/api/eval/sammenlign")
def eval_sammenlign(a: int, b: int):
    """Parret sammenligning af to kørsler på de cases, de har til fælles. Forskellen er B - A."""
    scores = scores_pr_koersel([a, b])
    fra, til = scores.get(a, {}), scores.get(b, {})
    ud = []
    for scorer in sorted(fra.keys() & til.keys()):
        ids = sorted(fra[scorer].keys() & til[scorer].keys())
        if ids:
            ud.append({"scorer": scorer, **parret([fra[scorer][i] for i in ids], [til[scorer][i] for i in ids])})
    return ud


@app.get("/api/eval/koersler")
def eval_koersler():
    koersler = hent(
        "select k.*, (select count(distinct testcase_id) from eval_resultater r where r.koersel_id = k.id) "
        "as antal_testcases from eval_koersler k order by k.tid desc"
    )
    pr_koersel = scores_pr_koersel([k["id"] for k in koersler])
    for k in koersler:
        k["scores"] = {}
        for scorer, cases in pr_koersel.get(k["id"], {}).items():
            gennemsnit, nedre, oevre = bootstrap_ki(list(cases.values()))
            k["scores"][scorer] = {"gennemsnit": gennemsnit, "antal": len(cases), "nedre": nedre, "oevre": oevre}
    return koersler


@app.get("/api/eval/koersler/{koersel_id}")
def eval_koersel(koersel_id: int):
    raekker = hent("select * from eval_koersler where id = ?", (koersel_id,))
    if not raekker:
        raise HTTPException(404, f"Ingen eval-kørsel med id {koersel_id}")
    return {
        **raekker[0],
        "resultater": hent(
            # En kørsel af søgningen alene har intet trace; så står spørgsmålet i søgeloggen
            "select r.*, coalesce(t.spoergsmaal, (select s.soegetekst from soegninger s "
            "where s.eval_koersel_id = r.koersel_id and s.testcase_id = r.testcase_id limit 1)) as spoergsmaal, t.svar "
            "from eval_resultater r left join traces t on t.id = r.trace_id "
            "where r.koersel_id = ? order by r.testcase_id, r.scorer",
            (koersel_id,),
        ),
    }


# -------------------------------------------------------------------------------------------------
# Gennemgang af kandidater til golden dataset (trin 3). Kandidaterne laves af evals/kandidater.py
# -------------------------------------------------------------------------------------------------


def skriv(sql, parametre=()):
    """Kører en insert/update og returnerer antal berørte rækker."""
    con = forbind()
    try:
        with con:
            return con.execute(sql, parametre).rowcount
    finally:
        con.close()


class Vurdering(BaseModel):
    vurdering: str | None = None  # bestaaet | ikke_bestaaet
    note: str | None = None


class Grad(BaseModel):
    grad: int | None = Field(None, ge=0, le=2)  # 2 = kernesag, 1 = nær variant/delvis, 0 = nej, null = fortryd


class Adfaerd(BaseModel):
    behavior: Literal["refuse", "clarify"] | None = None  # når ingen sag løser spørgsmålet. null = fortryd


class NySag(BaseModel):
    sagsid: str


class Noeglefakta(BaseModel):
    status: Literal["forslag", "godkendt", "afvist"] = "godkendt"
    tekst: str | None = None  # din rettede tekst. Tom = behold teksten


@app.get("/api/gennemgang")
def gennemgang():
    kandidater = hent(
        "select k.id, k.kategori, k.emne, k.spoergsmaal, k.vurdering, k.note, k.gennemgaaet, k.trace_id, "
        "k.behavior, k.claude_behavior, k.claude_note, t.status as trace_status, "
        "count(p.sagsid) as pool, count(p.grad) as maerket, "
        "count(*) filter (where p.claude_grad = 2) as claude_kerne, "
        "count(*) filter (where p.claude_grad = 1) as claude_variant, "
        "(select count(*) from noeglefakta n where n.kandidat_id = k.id) as fakta, "
        "(select count(*) from noeglefakta n where n.kandidat_id = k.id and n.status <> 'forslag') as fakta_vurderet "
        "from kandidater k left join traces t on t.id = k.trace_id "
        "left join kandidat_pool p on p.kandidat_id = k.id group by k.id order by k.id"
    )
    # par: hvor mange gange Claude gav grad c, og du gav grad d. Kun hvor begge har en mening
    par = {k["id"]: [] for k in kandidater}
    for r in hent("select kandidat_id, claude_grad as c, grad as d, count(*) as n from kandidat_pool "
                  "where grad is not null and claude_grad is not null group by 1, 2, 3"):
        par[r.pop("kandidat_id")].append(r)
    return [{**k, "par": par[k["id"]]} for k in kandidater]


@app.get("/api/gennemgang/{kandidat_id}")
def gennemgang_kandidat(kandidat_id: str):
    raekker = hent("select * from kandidater where id = ?", (kandidat_id,))
    if not raekker:
        raise HTTPException(404, f"Ingen kandidat med id {kandidat_id}")
    k = raekker[0]
    ids = [r["id"] for r in hent("select id from kandidater order by id")]
    i = ids.index(kandidat_id)
    trace = hent("select id, status, svar, kilder, ms_ialt, fejl from traces where id = ?", (k["trace_id"],))
    return {
        **k,
        "forrige": ids[i - 1] if i > 0 else None,
        "naeste": ids[i + 1] if i + 1 < len(ids) else None,
        "trace": trace[0] if trace else None,
        "noeglefakta": hent("select * from noeglefakta where kandidat_id = ? order by nr", (kandidat_id,)),
        "modellens_soegninger": hent(
            "select soegetekst, vaerktoej from soegninger where trace_id = ? order by id", (k["trace_id"],)
        ),
        # Bedste plads på tværs af metoderne først
        "pool": hent(
            "select p.*, s.kategori, s.emne, s.content from kandidat_pool p "
            "left join helpdesk_sager s on s.sagsid = p.sagsid where p.kandidat_id = ? "
            # Claudes relevante først i Claudes rækkefølge, så resten efter bedste søgeplads
            "order by p.claude_grad desc nulls last, p.claude_rang, "
            "min(coalesce(p.vektor_rang, 99), coalesce(p.ord_rang, 99), coalesce(p.model_rang, 99)), "
            "p.sagsid",
            (kandidat_id,),
        ),
    }


@app.put("/api/gennemgang/{kandidat_id}")
def gem_vurdering(kandidat_id: str, data: Vurdering):
    if data.vurdering not in (None, "bestaaet", "ikke_bestaaet"):
        raise HTTPException(400, "vurdering skal være bestaaet, ikke_bestaaet eller tom")
    skriv(
        "update kandidater set vurdering = ?, note = ?, "
        "gennemgaaet = case when ? is null and ? is null then null else nu() end where id = ?",
        (data.vurdering, data.note, data.vurdering, data.note, kandidat_id),
    )
    return {"ok": True}


@app.put("/api/gennemgang/{kandidat_id}/pool/{sagsid}")
def gem_grad(kandidat_id: str, sagsid: str, data: Grad):
    skriv(
        "update kandidat_pool set grad = ?, maerket = case when ? is null then null else nu() end "
        "where kandidat_id = ? and sagsid = ?",
        (data.grad, data.grad, kandidat_id, sagsid),
    )
    return {"ok": True}


@app.put("/api/gennemgang/{kandidat_id}/adfaerd")
def gem_adfaerd(kandidat_id: str, data: Adfaerd):
    skriv("update kandidater set behavior = ? where id = ?", (data.behavior, kandidat_id))
    return {"ok": True}


@app.put("/api/gennemgang/{kandidat_id}/noeglefakta/{nr}")
def gem_noeglefakta(kandidat_id: str, nr: int, data: Noeglefakta):
    """Godkend, afvis eller ret ét nøglefakta. Claudes oprindelige tekst bliver stående i claude_tekst."""
    tekst = (data.tekst or "").strip() or None
    antal = skriv("update noeglefakta set status = ?, tekst = coalesce(?, tekst), "
                  "vurderet = case when ? = 'forslag' then null else nu() end where kandidat_id = ? and nr = ?",
                  (data.status, tekst, data.status, kandidat_id, nr))
    if not antal:
        raise HTTPException(404, f"Intet nøglefakta {nr} for {kandidat_id}")
    return {"ok": True}


@app.post("/api/gennemgang/{kandidat_id}/noeglefakta")
def tilfoej_noeglefakta(kandidat_id: str, data: Noeglefakta):
    """Et nøglefakta, som Claude har overset. Dit eget er godkendt med det samme."""
    if not (data.tekst or "").strip():
        raise HTTPException(400, "Skriv en tekst")
    nr = hent("select coalesce(max(nr), 0) + 1 as nr from noeglefakta where kandidat_id = ?", (kandidat_id,))[0]["nr"]
    skriv("insert into noeglefakta (kandidat_id, nr, tekst, status, vurderet) values (?, ?, ?, 'godkendt', nu())",
          (kandidat_id, nr, data.tekst.strip()))
    return {"ok": True, "nr": nr}


@app.post("/api/gennemgang/{kandidat_id}/bekraeft")
def bekraeft_resten(kandidat_id: str):
    """Bekræfter Claudes forslag for alle sager til kandidaten, som du ikke har taget stilling til endnu."""
    antal = skriv(
        "update kandidat_pool set grad = claude_grad, maerket = nu() "
        "where kandidat_id = ? and grad is null and claude_grad is not null",
        (kandidat_id,),
    )
    return {"ok": True, "antal": antal}


@app.post("/api/gennemgang/{kandidat_id}/pool")
def tilfoej_til_pool(kandidat_id: str, data: NySag):
    """En relevant sag, som ingen søgemetode fandt. Den kommer i poolen uden plads og mærkes som kernesag."""
    sagsid = data.sagsid.strip().upper()
    if not hent("select 1 from helpdesk_sager where sagsid = ?", (sagsid,)):
        raise HTTPException(404, f"{sagsid} findes ikke blandt de indekserede sager")
    skriv(
        "insert into kandidat_pool (kandidat_id, sagsid, grad, maerket) values (?, ?, 2, nu()) "
        "on conflict (kandidat_id, sagsid) do update set grad = 2, maerket = nu()",
        (kandidat_id, sagsid),
    )
    return {"ok": True}


if __name__ == "__main__":
    logning(f"Chatbot-backend startet på port {PORT}. MCP: {MCP_URL}, model: {CHAT_MODEL}")
    logdb.afbryd_haengende_traces()
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")
