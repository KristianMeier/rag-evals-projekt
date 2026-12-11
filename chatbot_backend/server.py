"""Chatbottens BACKEND-server: kun en API. Den sender ingen sider til browseren.

    POST /api/spoerg   {"spoergsmaal": "...", "tilstand": "normal|iso|help_desk"}
                       ->   {"svar": "...", "kilder": ["[1] ...", ...]}

Tilstanden (dropdown'en på siden) bestemmer systemprompt og hvilke MCP-værktøjer modellen må bruge.
Se tilstande.py. "normal" har ingen værktøjer og går direkte til modellen.

Den har ingen direkte adgang til databasen. Alt går via MCP-serveren, præcis som i OpenWebUI:
    1. Henter værktøjerne fra MCP-serveren (list_tools) og beholder dem, tilstanden tillader
    2. Sender spørgsmål + værktøjer til sprogmodellen (qwen 4 via OpenRouter)
    3. Hvis modellen beder om et værktøj, kaldes det på MCP-serveren (call_tool),
       og resultatet sendes tilbage til modellen
    4. Gentages, indtil modellen svarer med tekst

Start fra projektmappen:  uv run python -m chatbot_backend.server   (port 7865)
Kræver, at MCP-serveren kører:  uv run python -m mcp_server.server
Siden i browseren leveres af frontend-serveren:  uv run python -m chatbot_frontend.server
"""

import json
import re
import time
import traceback
import uuid

import httpx
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from openai import AsyncOpenAI
from pydantic import BaseModel

from chatbot_backend.tilstande import STANDARD, TILSTANDE
from faelles.konfiguration import hemmeligheder, kraev
from faelles.logning import log_haendelse, logning

PORT = 7865
MCP_URL = "http://localhost:7862/mcp"  # MCP-serveren kører på samme maskine
CHAT_MODEL = "qwen/qwen4-35b-a3b"  # navnet som det står hos OpenRouter
TEMPERATUR = 0.1
MAKS_RUNDER = 3  # højst så mange værktøjsrunder pr. spørgsmål

# Linjerne "[1] Kilde: filnavn – overskrift" i søgeresultatet fra MCP-serveren
KILDE_LINJE = re.compile(r"^\[(\d+)\] Kilde: (.+)$", re.MULTILINE)
HENVISNING = re.compile(r"\[(\d+)\]")

kraev("OPENROUTER_API_KEY", "MCP_TOKEN")

chat_client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1", api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=300
)

app = FastAPI(title="ISO 42001 og help desk – chatbot-backend", docs_url=None, redoc_url=None)

# Siden kommer fra frontend-serveren på port 7864, altså en anden "origin" end denne server.
# Browseren kræver derfor CORS-tilladelse. Kun sider fra port 7864 får lov at kalde API'et.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://[^/]+:7864",
    allow_methods=["POST"],
    allow_headers=["Content-Type"],
)


class Spoergsmaal(BaseModel):
    """Det, browseren sender."""

    spoergsmaal: str
    tilstand: str = STANDARD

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


async def spoerg_model(spor_id, runde, beskeder, vaerktoejer=None):
    """Ét kald til sprogmodellen. Hele modellens svar i runden skrives i hændelsesloggen (log\\backend\\)."""
    start = time.perf_counter()
    ekstra = {"tools": vaerktoejer} if vaerktoejer else {}
    svar = await chat_client.chat.completions.create(
        model=CHAT_MODEL, messages=beskeder, temperature=TEMPERATUR, **ekstra
    )
    besked = svar.choices[0].message
    brug = svar.usage
    log_haendelse(
        "backend", "model_svar",
        id=spor_id, runde=runde, tekst=besked.content,
        vaerktoejskald=[
            {"navn": k.function.name, "argumenter": k.function.arguments} for k in (besked.tool_calls or [])
        ],
        finish_reason=svar.choices[0].finish_reason,
        tokens_ind=brug.prompt_tokens if brug else None,
        tokens_ud=brug.completion_tokens if brug else None,
        ms=round((time.perf_counter() - start) * 1000),
    )
    return besked


async def besvar(spoergsmaal, tilstand, spor_id):
    """Selve værktøjsløkken. Returnerer (svar, liste over værktøjskald, kilder {nr: navn})."""
    beskeder = [
        {"role": "system", "content": tilstand["prompt"]},
        {"role": "user", "content": spoergsmaal},
    ]
    tilladte = tilstand["vaerktoejer"]

    # Ingen værktøjer (Normal model): spørg modellen direkte, uden MCP
    if not tilladte:
        besked = await spoerg_model(spor_id, 1, beskeder)
        return besked.content, [], {}

    # X-Trace-Id gør, at MCP-serverens log får samme id som denne
    headers = {"Authorization": f"Bearer {hemmeligheder.MCP_TOKEN}", "X-Trace-Id": spor_id}
    async with httpx.AsyncClient(headers=headers, timeout=300) as http:
        async with streamable_http_client(MCP_URL, http_client=http) as (laes, skriv, *_):
            async with ClientSession(laes, skriv) as mcp:
                await mcp.initialize()

                # 1. Hent værktøjerne fra MCP-serveren, behold dem tilstanden tillader, og oversæt dem
                vaerktoejer = [
                    mcp_til_openai(v) for v in (await mcp.list_tools()).tools if v.name in tilladte
                ]
                kald_lavet = []
                kilder = {}
                tidligere = set()  # (værktøj, argumenter) for kald, der allerede er udført

                for runde in range(1, MAKS_RUNDER + 1):
                    # 2. Spørg modellen. Den svarer enten med tekst eller med værktøjskald
                    besked = await spoerg_model(spor_id, runde, beskeder, vaerktoejer)
                    if not besked.tool_calls:
                        return besked.content, kald_lavet, kilder  # 4. færdigt svar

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
                        kald_lavet.append(f"{k.function.name}({argumenter})")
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
                        log_haendelse(
                            "backend", "vaerktoej",
                            id=spor_id, runde=runde, navn=k.function.name, argumenter=argumenter,
                            tilladt=k.function.name in tilladte, dublet=dublet, resultat=tekst,
                            ms=round((time.perf_counter() - start) * 1000),
                        )
                        beskeder.append({"role": "tool", "tool_call_id": k.id, "content": tekst})

                # Modellen blev ved med at kalde værktøjer. Bed om et svar uden flere værktøjer
                besked = await spoerg_model(spor_id, "afsluttende", beskeder)
                return besked.content, kald_lavet, kilder


@app.post("/api/spoerg")
async def spoerg(data: Spoergsmaal):
    """Modtager et spørgsmål fra browseren og sender svaret tilbage som JSON (med id til loggen)."""
    spoergsmaal = data.spoergsmaal.strip()
    if not spoergsmaal:
        return JSONResponse({"svar": "Skriv et spørgsmål."}, status_code=400)
    navn = data.tilstand if data.tilstand in TILSTANDE else STANDARD
    tilstand = TILSTANDE[navn]
    spor_id = uuid.uuid4().hex[:6]

    start_tid = time.time()
    log_haendelse(
        "backend", "spoergsmaal",
        id=spor_id, tilstand=navn, spoergsmaal=spoergsmaal, model=CHAT_MODEL, temperatur=TEMPERATUR,
        prompt=tilstand["prompt"], vaerktoejer=tilstand["vaerktoejer"],
    )
    try:
        svar, kald_lavet, kilder = await besvar(spoergsmaal, tilstand, spor_id)
    except Exception as fejl:
        logning(f"WEB-MCP FEJL [{spor_id}] ({navn}) ved spørgsmål {spoergsmaal!r}: {fejl!r}\n{traceback.format_exc()}")
        log_haendelse("backend", "fejl", id=spor_id, fejl=repr(fejl), traceback=traceback.format_exc(),
                      ms_ialt=round((time.time() - start_tid) * 1000))
        return JSONResponse(
            {"svar": "Der skete en fejl. Prøv igen om lidt, eller kontakt servicedesk.", "id": spor_id},
            status_code=500,
        )

    kildeliste = brugte_kilder(svar, kilder)
    logning(
        f"Web-MCP-spørgsmål [{spor_id}] ({navn}): {spoergsmaal!r} | værktøjskald: {kald_lavet or 'ingen'} "
        f"| {time.time() - start_tid:.1f} sek."
    )
    log_haendelse("backend", "svar", id=spor_id, svar=svar, kilder=kildeliste, alle_kilder=kilder,
                  antal_vaerktoejskald=len(kald_lavet), ms_ialt=round((time.time() - start_tid) * 1000))
    return {"svar": svar, "kilder": kildeliste, "id": spor_id}


if __name__ == "__main__":
    logning(f"Chatbot-backend startet på port {PORT}. MCP: {MCP_URL}, model: {CHAT_MODEL}")
    log_haendelse("backend", "opstart", port=PORT, mcp=MCP_URL, model=CHAT_MODEL, temperatur=TEMPERATUR,
                  maks_runder=MAKS_RUNDER, tilstande=TILSTANDE)
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")
