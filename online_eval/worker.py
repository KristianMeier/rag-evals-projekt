"""Online evals: bedømmer rigtige svar fra chatten i baggrunden, mens brugeren allerede har fået sit svar.

    docker compose up -d worker               # kører i sin egen container (se docker-compose.yml)
    docker compose logs -f worker             # se, hvad den laver

Forløb:
    1. Chatbot-backenden svarer brugeren og sender eventet "svar.givet" med trace-id'et til køen (faelles/koe.py).
    2. Workeren henter beskeden, læser svaret og kilderne i databasen og lader dommeren bedømme faithfulness.
    3. Resultatet gemmes i tabellen online_evals og vises ved svaret i Log.

Det, en kø kræver af modtageren:
    - Idempotens: samme besked kan komme flere gange. Er svaret allerede bedømt, tælles det som en dublet og springes
      over, så dommeren ikke betales to gange. trace-id'et er nøglen.
    - Retries: fejler dommeren (fx 429 eller timeout), kaster workeren fejlen, og køen leverer beskeden igen senere.
    - Dead-letter: efter 5 forsøg flyttes beskeden til køen online-eval.dead, og svaret får status "fejlet".
    - Eventual consistency: scoren står først i databasen et stykke tid efter svaret. Siden skal kunne vise "bedømmes".

Test af fejl: ONLINE_EVAL_TVING_FEJL=1 får hvert forsøg til at fejle, så beskeden ender i dead-letter-køen.
Når fejlen er rettet, flyttes beskederne tilbage ("redrive"):
    docker compose exec app python -c "from faelles import koe; print(koe.genkoer_dead('online-eval'))"
"""

import os

from openai import OpenAI

from evals.koer_svar import DOMMER, doem, hent_trace
from faelles import koe
from faelles.db import forbind
from faelles.konfiguration import hemmeligheder
from faelles.llm import OPENROUTER_URL
from faelles.logning import logning

KOE = "online-eval"
TVING_FEJL = os.environ.get("ONLINE_EVAL_TVING_FEJL") == "1"

klient = OpenAI(base_url=OPENROUTER_URL, api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=180)


def gem(trace_id, **felter):
    con = forbind()
    try:
        with con:
            con.execute(f"update online_evals set {', '.join(f'{k} = ?' for k in felter)} where trace_id = ?",
                        (*felter.values(), trace_id))
    finally:
        con.close()


def behandl(data, besked_id, forsoeg):
    trace_id = data["trace_id"]
    con = forbind()
    try:
        spoergsmaal = con.execute("select spoergsmaal from traces where id = ?", (trace_id,)).fetchone()
        if not spoergsmaal:
            raise LookupError(f"tracet {trace_id} findes ikke i databasen")
        with con:
            # Idempotens: er svaret allerede bedømt, gøres intet, udover at dubletten tælles
            if con.execute("update online_evals set dubletter = dubletter + 1 where trace_id = ? and status = 'faerdig'",
                           (trace_id,)).rowcount:
                logning(f"[{trace_id}] er allerede bedømt. Dublet springes over")
                return
            con.execute("insert into online_evals (trace_id, status, forsoeg) values (?, 'koerer', ?) "
                        "on conflict (trace_id) do update set status = 'koerer', forsoeg = excluded.forsoeg",
                        (trace_id, forsoeg))
        trace = hent_trace(con, trace_id)
    finally:
        con.close()

    try:
        if TVING_FEJL:
            raise RuntimeError("tvunget fejl (ONLINE_EVAL_TVING_FEJL=1)")
        # Ét forsøg pr. levering: køen står for at prøve igen, så det ikke sker to steder
        score, begrundelse, pris = doem(klient, spoergsmaal[0], trace, forsoeg_ialt=1, kast_fejl=True)
    except Exception as fejl:
        sidste = forsoeg >= koe.MAKS_FORSOEG
        gem(trace_id, status="fejlet" if sidste else "koerer", fejl=repr(fejl))
        raise

    gem(trace_id, status="faerdig", faithfulness=score, begrundelse=begrundelse, dommer=DOMMER, pris_usd=pris,
        fejl=None, faerdig=_nu())
    logning(f"[{trace_id}] bedømt i forsøg {forsoeg}: faithfulness {'-' if score is None else f'{score:.2f}'}")


def _nu():
    con = forbind()
    try:
        return con.execute("select nu()").fetchone()[0]
    finally:
        con.close()


if __name__ == "__main__":
    if TVING_FEJL:
        logning("ONLINE_EVAL_TVING_FEJL=1: alle forsøg fejler med vilje")
    koe.lyt(KOE, behandl, log=logning)
