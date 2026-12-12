"""MCP-server, der giver OpenWebUI (og andre MCP-klienter) værktøjer til at søge i
ISO 42001-dokumenterne (soeg_iso_procedurer) og i løste help desk-sager (soeg_helpdesk_sager).

Startes af start_alle.py i containeren app (docker compose up)
Transport: Streamable HTTP på http://localhost:7862/mcp
Adgang:    Authorization: Bearer <MCP_TOKEN fra .env>
"""

import contextvars
import hmac
import time
import traceback

import uvicorn
from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

from faelles.konfiguration import hemmeligheder, kraev
from faelles import soegning
from faelles.llm import EMBED_MODEL
from faelles import logning as logdb
from faelles.logning import logning
from mcp_server import soeg_help_desk, soeg_iso

PORT = 7862

# Spørgsmålets id fra headeren X-Trace-Id (sat af chatbot-backenden). OpenWebUI sender ingen, så er den None
SPOR_ID = contextvars.ContextVar("spor_id", default=None)
# Søgemetode og reranker fra headerne X-Soegemetode og X-Reranker (sat af chatbot-backenden). Ellers standarden
SOEGEMETODE = contextvars.ContextVar("soegemetode", default=soegning.STANDARD_METODE)
RERANKER = contextvars.ContextVar("reranker", default=None)

kraev("MCP_TOKEN")

server = MCPServer(
    name="ISO 42001 og help desk",
    instructions=(
        "Søger i dokumenterne til Danmarks Statistiks AI-ledelsessystem (AIMS) efter ISO/IEC 42001 "
        "(AI-politik, roller og ansvar, AI-risikovurdering og konsekvensvurdering, AI-systemers livscyklus, "
        "data til AI, information til interessenter, brug af AI, leverandører, overvågning og forbedring) "
        "og i løste help desk-sager (IT-problemer og deres løsninger). "
        "Brug soeg_iso_procedurer til regler, procedurer eller ansvar for udvikling og brug af AI, "
        "og soeg_helpdesk_sager til praktiske IT-problemer. "
        "Svar ud fra de fundne tekster, og henvis til kilderne med nummer."
    ),
)


def log_soegning(vaerktoej, spoergsmaal, antal, kandidater, maalinger, start_tid, kilde, overskrift):
    """Skriver søgningen og ALLE kandidater i databasen. De første 'antal' gik til modellen.
    kilde/overskrift henter felterne fra en række."""
    logdb.log_soegning(
        SPOR_ID.get(), vaerktoej, spoergsmaal, antal, EMBED_MODEL,
        ms_ialt=round((time.time() - start_tid) * 1000), maalinger=maalinger,
        soegemetode=SOEGEMETODE.get(), reranker=RERANKER.get(),
        traef=[
            {"rang": i, "kilde": kilde(k["raekke"]), "overskrift": overskrift(k["raekke"]),
             "afstand": round(k["afstand"], 4), "uddrag": str(k["raekke"][-2])[:500],
             **{f: k[f] for f in ("vektor_rang", "ord_rang", "rrf_score", "foer_rang", "rerank_score")}}
            for i, k in enumerate(kandidater, start=1)
        ],
    )


def log_fejl(vaerktoej, spoergsmaal, antal, start_tid, fejl):
    logning(f"MCP FEJL ved {vaerktoej} {spoergsmaal!r}: {fejl!r}\n{traceback.format_exc()}")
    logdb.log_soegning(SPOR_ID.get(), vaerktoej, spoergsmaal, antal, EMBED_MODEL,
                       ms_ialt=round((time.time() - start_tid) * 1000), fejl=f"{fejl!r}\n{traceback.format_exc()}",
                       soegemetode=SOEGEMETODE.get(), reranker=RERANKER.get())


@server.tool()
def soeg_iso_procedurer(spoergsmaal: str, antal: int = 5) -> str:
    """Finder de mest relevante afsnit i AI-ledelsessystemets ISO 42001-dokumenter (politikker, procedurer, skabeloner).

    Args:
        spoergsmaal: Emnet eller spørgsmålet. Dokumenterne er på engelsk, så søg helst på engelsk,
            fx "AI impact assessment" eller "who approves a new AI system".
        antal: Hvor mange afsnit der skal returneres (1-10).
    """
    start_tid = time.time()
    antal = max(1, min(int(antal), 10))
    try:
        kandidater, maalinger = soeg_iso.retrieve_chunks(spoergsmaal, antal, SOEGEMETODE.get(), RERANKER.get())
        chunks = [k["raekke"] for k in kandidater[:antal]]
    except Exception as fejl:
        log_fejl("soeg_iso_procedurer", spoergsmaal, antal, start_tid, fejl)
        return "Søgningen i ISO 42001-dokumenterne fejlede. Prøv igen om lidt, eller kontakt servicedesk."
    filer = ", ".join(sorted({c[0] for c in chunks}))
    logning(f"MCP-søgning [{SPOR_ID.get()}]: {spoergsmaal!r} | kilder: {filer} | {time.time() - start_tid:.1f} sek.")
    log_soegning("soeg_iso_procedurer", spoergsmaal, antal, kandidater, maalinger, start_tid,
                 kilde=lambda r: r[0], overskrift=lambda r: r[1])
    if not chunks:
        return "Der blev ikke fundet noget i ISO 42001-dokumenterne."
    return (
        "Relevante afsnit fra ISO 42001-dokumenterne (på engelsk). Svar kun ud fra disse, "
        "og henvis til kilderne med nummer og filnavn.\n\n" + soeg_iso.formater_kontekst(chunks)
    )


@server.tool()
def soeg_helpdesk_sager(spoergsmaal: str, antal: int = 5) -> str:
    """Finder tidligere, løste help desk-sager, der ligner brugerens IT-problem.

    Args:
        spoergsmaal: Brugerens problem på dansk, fx "Word siger produktet er ikke aktiveret".
        antal: Hvor mange sager der skal returneres (1-10).
    """
    start_tid = time.time()
    antal = max(1, min(int(antal), 10))
    try:
        kandidater, maalinger = soeg_help_desk.retrieve_sager(spoergsmaal, antal, SOEGEMETODE.get(), RERANKER.get())
        sager = [k["raekke"] for k in kandidater[:antal]]
    except Exception as fejl:
        log_fejl("soeg_helpdesk_sager", spoergsmaal, antal, start_tid, fejl)
        return "Søgningen i help desk-sagerne fejlede. Prøv igen om lidt, eller kontakt servicedesk."
    logning(
        f"MCP-help desk-søgning [{SPOR_ID.get()}]: {spoergsmaal!r} | sager: {', '.join(s[0] for s in sager)} "
        f"| {time.time() - start_tid:.1f} sek."
    )
    log_soegning("soeg_helpdesk_sager", spoergsmaal, antal, kandidater, maalinger, start_tid,
                 kilde=lambda r: r[0], overskrift=lambda r: f"{r[1]} > {r[2]}")
    if not sager:
        return "Der blev ikke fundet nogen lignende help desk-sager."
    return (
        "Lignende, løste help desk-sager. Brug løsningerne som udgangspunkt, men kun hvis problemet "
        "faktisk ligner. Henvis til sagerne med nummer.\n\n" + soeg_help_desk.formater_sager(sager)
    )


class KraevToken:
    """Afviser kald uden 'Authorization: Bearer <MCP_TOKEN>'."""

    def __init__(self, app):
        self.app = app
        self.forventet = f"Bearer {hemmeligheder.MCP_TOKEN}".encode()

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            headers = dict(scope.get("headers", []))
            header = headers.get(b"authorization", b"")
            if not hmac.compare_digest(header, self.forventet):
                await send({"type": "http.response.start", "status": 401,
                            "headers": [(b"content-type", b"text/plain; charset=utf-8")]})
                await send({"type": "http.response.body", "body": "Manglende eller forkert token".encode()})
                return
            # Værktøjerne kører i en opgave, der arver denne kontekst, så de kan læse id'et
            spor_id = headers.get(b"x-trace-id", b"").decode("ascii", "replace")[:32] or None
            SPOR_ID.set(spor_id)
            metode = headers.get(b"x-soegemetode", b"").decode("ascii", "replace")
            SOEGEMETODE.set(metode if metode in soegning.METODER else soegning.STANDARD_METODE)
            reranker = headers.get(b"x-reranker", b"").decode("ascii", "replace")
            RERANKER.set(reranker if reranker in soegning.RERANKERE else None)
        await self.app(scope, receive, send)


app = KraevToken(
    server.streamable_http_app(
        stateless_http=True,  # ingen sessioner at holde styr på; hvert kald står alene
        host="0.0.0.0",
        # Adgang styres med token. DNS-rebinding-beskyttelsen er slået fra, så OpenWebUI
        # kan kalde serveren med både maskinnavn, fuldt domænenavn og IP-adresse.
        transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
    )
)

if __name__ == "__main__":
    logning(
        f"MCP-server startet på port {PORT} (/mcp). Embedding: {EMBED_MODEL}, "
        f"tabeller: {soeg_iso.TABEL}, {soeg_help_desk.TABEL}"
    )
    uvicorn.run(app, host="0.0.0.0", port=PORT, log_level="warning")
