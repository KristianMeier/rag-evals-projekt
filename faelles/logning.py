"""Logning.

logning():   kort linje i konsollen (ses med  docker compose logs -f app).
Resten:      den rigtige log i databasen (tabellerne står i faelles/skema.sql) og vises i frontenden under "Log".

    traces          ét spørgsmål hele vejen gennem systemet (start_trace -> log_trin ... -> afslut_trace)
    trace_trin      hvert modelkald og værktøjskald i et trace
    soegninger      hver søgning i MCP-serveren, med træffene i soege_traef
    indlaesninger   hver indlæsning af data

Fejler en skrivning til databasen, vises det kun i konsollen. Logning må aldrig stoppe et svar.
"""

import traceback
from datetime import datetime

from faelles.db import forbind, til_json
from settings import BACKEND

# "azure": det samme sendes også til Application Insights (faelles/telemetri.py). Den lokale log kører altid
telemetri = None
if BACKEND["monitorering"] == "azure":
    from faelles import telemetri


def logning(log_besked):
    """Tidspunkt + besked i konsollen."""
    print(f"{datetime.now():%d-%m-%Y %H:%M:%S} {log_besked}", flush=True)


def _send(funktion, *args, **kwargs):
    """Sender til Application Insights, hvis det er valgt. Fejl vises kun i konsollen, ligesom ved den lokale log."""
    if telemetri:
        try:
            getattr(telemetri, funktion)(*args, **kwargs)
        except Exception as fejl:
            logning(f"Kunne ikke sende {funktion} til Application Insights: {fejl!r}")


def _skriv(sql, parametre=()):
    """Kører én sætning i sin egen forbindelse. Fejl vises kun i konsollen."""
    try:
        con = forbind()
        try:
            with con:
                con.execute(sql, parametre)
        finally:
            con.close()
    except Exception as fejl:
        logning(f"Kunne ikke skrive til loggen i databasen: {fejl!r}\n{traceback.format_exc()}")


# ---------------------------------------------------------------------------------------------
# Traces (chatbot-backenden)
# ---------------------------------------------------------------------------------------------

def start_trace(trace_id, kilde, tilstand, spoergsmaal, chat_model, temperatur, systemprompt, prompt_hash,
                embed_model, eval_koersel_id=None, testcase_id=None, soegemetode=None, reranker=None):
    """Opretter tracet, før modellen spørges, så også et spørgsmål, der fejler eller hænger, kan ses."""
    _skriv(
        "insert into traces (id, kilde, eval_koersel_id, testcase_id, tilstand, spoergsmaal, chat_model, "
        "temperatur, systemprompt, prompt_hash, embed_model, soegemetode, reranker) "
        "values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (trace_id, kilde, eval_koersel_id, testcase_id, tilstand, spoergsmaal, chat_model, temperatur,
         systemprompt, prompt_hash, embed_model, soegemetode, reranker),
    )
    _send("start_trace", trace_id, tilstand=tilstand, spoergsmaal=spoergsmaal, chat_model=chat_model,
          temperatur=temperatur, prompt_hash=prompt_hash, soegemetode=soegemetode, reranker=reranker,
          eval_koersel_id=eval_koersel_id, testcase_id=testcase_id)


def log_modelkald(trace_id, nr, runde, ms, tekst, taenkning, vaerktoejskald, finish_reason,
                  tokens_ind, tokens_ud, tokens_taenkning, pris_usd):
    _skriv(
        "insert into trace_trin (trace_id, nr, type, runde, ms, tekst, taenkning, vaerktoejskald, finish_reason, "
        "tokens_ind, tokens_ud, tokens_taenkning, pris_usd) "
        "values (?, ?, 'modelkald', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (trace_id, nr, str(runde), ms, tekst, taenkning, til_json(vaerktoejskald), finish_reason,
         tokens_ind, tokens_ud, tokens_taenkning, pris_usd),
    )
    _send("modelkald", trace_id, nr, ms, None, finish_reason, tokens_ind, tokens_ud, tokens_taenkning, pris_usd)


def log_vaerktoejskald(trace_id, nr, runde, ms, vaerktoej, argumenter, resultat, tilladt, dublet):
    _skriv(
        "insert into trace_trin (trace_id, nr, type, runde, ms, vaerktoej, argumenter, resultat, tilladt, dublet) "
        "values (?, ?, 'vaerktoejskald', ?, ?, ?, ?, ?, ?, ?)",
        (trace_id, nr, str(runde), ms, vaerktoej, til_json(argumenter), resultat, tilladt, dublet),
    )
    _send("vaerktoejskald", trace_id, nr, ms, vaerktoej, tilladt, dublet)


def afslut_trace(trace_id, status, ms_ialt, svar=None, kilder=None, fejl=None, antal_modelkald=0,
                 antal_vaerktoejskald=0, tokens_ind=0, tokens_ud=0, pris_usd=0.0):
    _skriv(
        "update traces set status = ?, ms_ialt = ?, svar = ?, kilder = ?, fejl = ?, antal_modelkald = ?, "
        "antal_vaerktoejskald = ?, tokens_ind = ?, tokens_ud = ?, pris_usd = ? where id = ?",
        (status, ms_ialt, svar, til_json(kilder), fejl, antal_modelkald, antal_vaerktoejskald,
         tokens_ind, tokens_ud, pris_usd, trace_id),
    )
    _send("afslut_trace", trace_id, status, ms_ialt, tokens_ind, tokens_ud, pris_usd, antal_modelkald,
          antal_vaerktoejskald, fejl=fejl)


# ---------------------------------------------------------------------------------------------
# Søgninger (MCP-serveren) og indlæsninger
# ---------------------------------------------------------------------------------------------

def log_soegning(trace_id, vaerktoej, soegetekst, antal, embed_model, ms_ialt, maalinger=None, traef=None,
                 fejl=None, soegemetode=None, reranker=None, eval_koersel_id=None, testcase_id=None):
    """traef: liste af dicts med rang, kilde, overskrift, afstand og uddrag, og evt. vektor_rang, ord_rang,
    rrf_score, foer_rang og rerank_score. Kun træf med rang <= antal gik til modellen."""
    maalinger = maalinger or {}
    try:
        con = forbind()
        try:
            with con:  # søgning og træf i samme transaktion
                soegning_id = con.execute(
                    "insert into soegninger (trace_id, vaerktoej, soegetekst, antal, embed_model, ms_embed, ms_db, "
                    "ms_ialt, fejl, soegemetode, reranker, hentet, ms_rerank, rerank_pris_usd, eval_koersel_id, testcase_id) "
                    "values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (trace_id, vaerktoej, soegetekst, antal, embed_model, maalinger.get("ms_embed"),
                     maalinger.get("ms_db"), ms_ialt, fejl, soegemetode, reranker, maalinger.get("hentet"),
                     maalinger.get("ms_rerank"), maalinger.get("rerank_pris_usd"),
                     eval_koersel_id, testcase_id),
                ).lastrowid
                for t in traef or []:
                    con.execute(
                        "insert into soege_traef (soegning_id, rang, kilde, overskrift, afstand, uddrag, "
                        "vektor_rang, ord_rang, rrf_score, foer_rang, rerank_score) "
                        "values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (soegning_id, t["rang"], t["kilde"], t["overskrift"], t["afstand"], t["uddrag"],
                         t.get("vektor_rang"), t.get("ord_rang"), t.get("rrf_score"), t.get("foer_rang"),
                         t.get("rerank_score")),
                    )
        finally:
            con.close()
    except Exception as fejl_ved_log:
        logning(f"Kunne ikke skrive søgningen til loggen: {fejl_ved_log!r}")
    _send("soegning", trace_id, vaerktoej, soegetekst, antal, ms_ialt, maalinger, traef, fejl, soegemetode, reranker)


def log_indlaesning(tabel, antal, embed_model, ms_ialt, frasorteret=None, fejl=None):
    _skriv(
        "insert into indlaesninger (tabel, antal, frasorteret, embed_model, ms_ialt, fejl) "
        "values (?, ?, ?, ?, ?, ?)",
        (tabel, antal, frasorteret, embed_model, ms_ialt, fejl),
    )


def afbryd_haengende_traces():
    """Ved opstart: spørgsmål, der stadig "kørte", da backenden stoppede, bliver aldrig færdige."""
    _skriv("update traces set status = 'fejl', fejl = 'Afbrudt: backenden blev genstartet, mens spørgsmålet kørte' "
           "where status = 'koerer'")
