"""Chatbottens BACKEND-server: en API. Siden (Angular) ligger i frontend\\ og kalder den via /api.

    POST /api/spoerg              {"spoergsmaal": "...", "tilstand": "normal|iso|help_desk"}
                                  ->   {"svar": "...", "kilder": ["[1] ...", ...], "id": "<trace-id>"}
    GET  /api/tilstande           tilstandene til dropdown'en
    GET  /api/oversigt            tal til forsiden af loggen
    GET  /api/traces              de seneste spørgsmål          GET /api/traces/<id>   ét spørgsmål med alle trin
    GET  /api/soegninger          de seneste søgninger i MCP-serveren med træf
    GET  /api/indlaesninger       indlæsningerne af data
    GET  /api/eval/koersler       eval-kørsler med gennemsnit   GET /api/eval/koersler/<id>   én kørsel med alle scores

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

import hashlib
import json
import re
import time
import traceback
import uuid

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI
from psycopg2.extras import RealDictCursor
from pydantic import BaseModel

from chatbot_backend.tilstande import STANDARD, TILSTANDE
from faelles import logning as logdb
from faelles.db import forbind
from faelles.konfiguration import hemmeligheder, kraev
from faelles.llm import EMBED_MODEL
from faelles.logning import logning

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


class Spor:
    """Ét trace: id'et, rækkefølgen af trinene og summerne for hele spørgsmålet."""

    def __init__(self, trace_id):
        self.id = trace_id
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


async def spoerg_model(spor, runde, beskeder, vaerktoejer=None):
    """Ét kald til sprogmodellen. Hele svaret, tokens og pris skrives som et trin i tracet."""
    start = time.perf_counter()
    ekstra = {"tools": vaerktoejer} if vaerktoejer else {}
    svar = await chat_client.chat.completions.create(
        model=CHAT_MODEL, messages=beskeder, temperature=TEMPERATUR,
        extra_body={"usage": {"include": True}},  # OpenRouter sender så prisen med
        **ekstra,
    )
    besked = svar.choices[0].message
    brug = svar.usage
    pris = (brug.model_extra or {}).get("cost") if brug else None
    detaljer = getattr(brug, "completion_tokens_details", None)
    taenkning = (besked.model_extra or {}).get("reasoning") or (besked.model_extra or {}).get("reasoning_content")

    spor.modelkald += 1
    spor.tokens_ind += (brug.prompt_tokens or 0) if brug else 0
    spor.tokens_ud += (brug.completion_tokens or 0) if brug else 0
    spor.pris_usd += pris or 0.0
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


async def besvar(spoergsmaal, tilstand, spor):
    """Selve værktøjsløkken. Returnerer (svar, kilder {nr: navn})."""
    beskeder = [
        {"role": "system", "content": tilstand["prompt"]},
        {"role": "user", "content": spoergsmaal},
    ]
    tilladte = tilstand["vaerktoejer"]

    # Ingen værktøjer (Normal model): spørg modellen direkte, uden MCP
    if not tilladte:
        besked = await spoerg_model(spor, 1, beskeder)
        return besked.content, {}

    # X-Trace-Id gør, at MCP-serveren logger søgningerne med samme id som dette trace
    headers = {"Authorization": f"Bearer {hemmeligheder.MCP_TOKEN}", "X-Trace-Id": spor.id}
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

                for runde in range(1, MAKS_RUNDER + 1):
                    # 2. Spørg modellen. Den svarer enten med tekst eller med værktøjskald
                    besked = await spoerg_model(spor, runde, beskeder, vaerktoejer)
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
                        logdb.log_vaerktoejskald(
                            spor.id, spor.naeste_nr(), runde, ms=round((time.perf_counter() - start) * 1000),
                            vaerktoej=k.function.name, argumenter=argumenter, resultat=tekst,
                            tilladt=k.function.name in tilladte, dublet=dublet,
                        )
                        beskeder.append({"role": "tool", "tool_call_id": k.id, "content": tekst})

                # Modellen blev ved med at kalde værktøjer. Bed om et svar uden flere værktøjer
                besked = await spoerg_model(spor, "afsluttende", beskeder)
                return besked.content, kilder


@app.post("/api/spoerg")
async def spoerg(data: Spoergsmaal):
    """Modtager et spørgsmål og sender svaret tilbage som JSON med trace-id'et."""
    spoergsmaal = data.spoergsmaal.strip()
    if not spoergsmaal:
        return JSONResponse({"svar": "Skriv et spørgsmål."}, status_code=400)
    navn = data.tilstand if data.tilstand in TILSTANDE else STANDARD
    tilstand = TILSTANDE[navn]
    spor = Spor(uuid.uuid4().hex[:10])
    start_tid = time.time()

    logdb.start_trace(
        spor.id, data.kilde, navn, spoergsmaal, CHAT_MODEL, TEMPERATUR, tilstand["prompt"],
        prompt_hash=hashlib.sha256(tilstand["prompt"].encode()).hexdigest()[:12],
        embed_model=EMBED_MODEL if tilstand["vaerktoejer"] else None,
        eval_koersel_id=data.eval_koersel_id, testcase_id=data.testcase_id,
    )

    def afslut(status, **felter):
        logdb.afslut_trace(
            spor.id, status, ms_ialt=round((time.time() - start_tid) * 1000),
            antal_modelkald=spor.modelkald, antal_vaerktoejskald=spor.vaerktoejskald,
            tokens_ind=spor.tokens_ind, tokens_ud=spor.tokens_ud, pris_usd=spor.pris_usd, **felter,
        )

    try:
        svar, kilder = await besvar(spoergsmaal, tilstand, spor)
    except Exception as fejl:
        logning(f"FEJL [{spor.id}] ({navn}) ved spørgsmål {spoergsmaal!r}: {fejl!r}\n{traceback.format_exc()}")
        afslut("fejl", fejl=f"{fejl!r}\n{traceback.format_exc()}")
        return JSONResponse(
            {"svar": "Der skete en fejl. Se tracet i loggen.", "kilder": [], "id": spor.id}, status_code=500
        )

    kildeliste = brugte_kilder(svar, kilder)
    afslut("ok", svar=svar, kilder=kildeliste)
    logning(f"Spørgsmål [{spor.id}] ({navn}): {spoergsmaal!r} | {spor.vaerktoejskald} værktøjskald "
            f"| {time.time() - start_tid:.1f} sek.")
    return {"svar": svar, "kilder": kildeliste, "id": spor.id}


# -------------------------------------------------------------------------------------------------
# Læsning af loggen og eval-resultaterne (til frontenden). Almindelige def'er: FastAPI kører dem i
# en tråd, så de ikke blokerer spørgsmål, der er i gang.
# -------------------------------------------------------------------------------------------------

SOEGNINGER_MED_TRAEF = """
    select s.*, coalesce(json_agg(t order by t.rang) filter (where t.rang is not null), '[]') as traef
    from soegninger s left join soege_traef t on t.soegning_id = s.id
    {hvor}
    group by s.id
    order by s.tid {orden}
    limit %s
"""


def hent(sql, parametre=()):
    """Kører en select og returnerer rækkerne som dicts."""
    con = forbind()
    try:
        with con.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, parametre)
            return cur.fetchall()
    finally:
        con.close()


@app.get("/api/tilstande")
def tilstande():
    return [{"id": noegle, "navn": t["navn"], "vaerktoejer": t["vaerktoejer"]} for noegle, t in TILSTANDE.items()]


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
            "select distinct on (tabel) tabel, tid, antal, frasorteret, embed_model from indlaesninger "
            "where fejl is null order by tabel, tid desc"
        ),
        "data": hent(
            "select 'iso_procedure' as tabel, count(*) as antal from iso_procedure "
            "union all select 'helpdesk_sager', count(*) from helpdesk_sager"
        ),
    }


@app.get("/api/traces")
def traces(limit: int = 200, kilde: str | None = None, tilstand: str | None = None):
    return hent(
        "select id, tid, kilde, tilstand, spoergsmaal, status, ms_ialt, antal_modelkald, antal_vaerktoejskald, "
        "tokens_ind, tokens_ud, pris_usd, chat_model, prompt_hash, eval_koersel_id, testcase_id "
        "from traces where (%s::text is null or kilde = %s) and (%s::text is null or tilstand = %s) "
        "order by tid desc limit %s",
        (kilde, kilde, tilstand, tilstand, min(limit, 1000)),
    )


@app.get("/api/traces/{trace_id}")
def trace(trace_id: str):
    raekker = hent("select * from traces where id = %s", (trace_id,))
    if not raekker:
        raise HTTPException(404, f"Intet trace med id {trace_id}")
    return {
        **raekker[0],
        "trin": hent("select * from trace_trin where trace_id = %s order by nr", (trace_id,)),
        "soegninger": hent(SOEGNINGER_MED_TRAEF.format(hvor="where s.trace_id = %s", orden="asc"),
                           (trace_id, 100)),
    }


@app.get("/api/soegninger")
def soegninger(limit: int = 200):
    return hent(SOEGNINGER_MED_TRAEF.format(hvor="", orden="desc"), (min(limit, 1000),))


@app.get("/api/indlaesninger")
def indlaesninger():
    return hent("select * from indlaesninger order by tid desc limit 200")


@app.get("/api/eval/koersler")
def eval_koersler():
    return hent(
        "select k.*, (select count(distinct testcase_id) from eval_resultater r where r.koersel_id = k.id) "
        "as antal_testcases, (select json_object_agg(scorer, json_build_object('gennemsnit', gns, 'antal', n)) "
        "from (select scorer, avg(score) as gns, count(*) as n from eval_resultater r "
        "where r.koersel_id = k.id group by scorer) x) as scores "
        "from eval_koersler k order by k.tid desc"
    )


@app.get("/api/eval/koersler/{koersel_id}")
def eval_koersel(koersel_id: int):
    raekker = hent("select * from eval_koersler where id = %s", (koersel_id,))
    if not raekker:
        raise HTTPException(404, f"Ingen eval-kørsel med id {koersel_id}")
    return {
        **raekker[0],
        "resultater": hent(
            "select r.*, t.spoergsmaal, t.svar from eval_resultater r left join traces t on t.id = r.trace_id "
            "where r.koersel_id = %s order by r.testcase_id, r.scorer",
            (koersel_id,),
        ),
    }


if __name__ == "__main__":
    logning(f"Chatbot-backend startet på port {PORT}. MCP: {MCP_URL}, model: {CHAT_MODEL}")
    logdb.afbryd_haengende_traces()
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")
