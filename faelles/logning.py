"""Logning.

logning():   kort linje i konsollen (ses med  docker compose logs -f app).
Resten:      den rigtige log i Postgres (tabellerne står i db/init.sql) og vises i frontenden under "Log".

    traces          ét spørgsmål hele vejen gennem systemet (start_trace -> log_trin ... -> afslut_trace)
    trace_trin      hvert modelkald og værktøjskald i et trace
    soegninger      hver søgning i MCP-serveren, med træffene i soege_traef
    indlaesninger   hver indlæsning af data

Fejler en skrivning til databasen, vises det kun i konsollen. Logning må aldrig stoppe et svar.
"""

import json
import traceback
from datetime import datetime

from psycopg2.extras import Json

from faelles.db import forbind


def logning(log_besked):
    """Tidspunkt + besked i konsollen."""
    print(f"{datetime.now():%d-%m-%Y %H:%M:%S} {log_besked}", flush=True)


def _skriv(sql, parametre=(), hent_id=False):
    """Kører én sætning i sin egen forbindelse. Returnerer id'et, hvis hent_id. Fejl vises kun i konsollen."""
    try:
        con = forbind()
        try:
            with con, con.cursor() as cur:
                cur.execute(sql, parametre)
                return cur.fetchone()[0] if hent_id else None
        finally:
            con.close()
    except Exception as fejl:
        logning(f"Kunne ikke skrive til loggen i databasen: {fejl!r}\n{traceback.format_exc()}")
        return None


def _json(vaerdi):
    """Python-værdi -> jsonb. Alt, der ikke er JSON, gemmes som tekst."""
    return None if vaerdi is None else Json(vaerdi, dumps=lambda v: json.dumps(v, ensure_ascii=False, default=str))


# ---------------------------------------------------------------------------------------------
# Traces (chatbot-backenden)
# ---------------------------------------------------------------------------------------------

def start_trace(trace_id, kilde, tilstand, spoergsmaal, chat_model, temperatur, systemprompt, prompt_hash,
                embed_model, eval_koersel_id=None, testcase_id=None, soegemetode=None, reranker=None):
    """Opretter tracet, før modellen spørges, så også et spørgsmål, der fejler eller hænger, kan ses."""
    _skriv(
        "insert into traces (id, kilde, eval_koersel_id, testcase_id, tilstand, spoergsmaal, chat_model, "
        "temperatur, systemprompt, prompt_hash, embed_model, soegemetode, reranker) "
        "values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
        (trace_id, kilde, eval_koersel_id, testcase_id, tilstand, spoergsmaal, chat_model, temperatur,
         systemprompt, prompt_hash, embed_model, soegemetode, reranker),
    )


def log_modelkald(trace_id, nr, runde, ms, tekst, taenkning, vaerktoejskald, finish_reason,
                  tokens_ind, tokens_ud, tokens_taenkning, pris_usd):
    _skriv(
        "insert into trace_trin (trace_id, nr, type, runde, ms, tekst, taenkning, vaerktoejskald, finish_reason, "
        "tokens_ind, tokens_ud, tokens_taenkning, pris_usd) "
        "values (%s, %s, 'modelkald', %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
        (trace_id, nr, str(runde), ms, tekst, taenkning, _json(vaerktoejskald), finish_reason,
         tokens_ind, tokens_ud, tokens_taenkning, pris_usd),
    )


def log_vaerktoejskald(trace_id, nr, runde, ms, vaerktoej, argumenter, resultat, tilladt, dublet):
    _skriv(
        "insert into trace_trin (trace_id, nr, type, runde, ms, vaerktoej, argumenter, resultat, tilladt, dublet) "
        "values (%s, %s, 'vaerktoejskald', %s, %s, %s, %s, %s, %s, %s)",
        (trace_id, nr, str(runde), ms, vaerktoej, _json(argumenter), resultat, tilladt, dublet),
    )


def afslut_trace(trace_id, status, ms_ialt, svar=None, kilder=None, fejl=None, antal_modelkald=0,
                 antal_vaerktoejskald=0, tokens_ind=0, tokens_ud=0, pris_usd=0.0):
    _skriv(
        "update traces set status = %s, ms_ialt = %s, svar = %s, kilder = %s, fejl = %s, antal_modelkald = %s, "
        "antal_vaerktoejskald = %s, tokens_ind = %s, tokens_ud = %s, pris_usd = %s where id = %s",
        (status, ms_ialt, svar, _json(kilder), fejl, antal_modelkald, antal_vaerktoejskald,
         tokens_ind, tokens_ud, pris_usd, trace_id),
    )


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
            with con, con.cursor() as cur:  # søgning og træf i samme transaktion
                cur.execute(
                    "insert into soegninger (trace_id, vaerktoej, soegetekst, antal, embed_model, ms_embed, ms_db, "
                    "ms_ialt, fejl, soegemetode, reranker, hentet, ms_rerank, rerank_pris_usd, eval_koersel_id, testcase_id) "
                    "values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) returning id",
                    (trace_id, vaerktoej, soegetekst, antal, embed_model, maalinger.get("ms_embed"),
                     maalinger.get("ms_db"), ms_ialt, fejl, soegemetode, reranker, maalinger.get("hentet"),
                     maalinger.get("ms_rerank"), maalinger.get("rerank_pris_usd"),
                     eval_koersel_id, testcase_id),
                )
                soegning_id = cur.fetchone()[0]
                for t in traef or []:
                    cur.execute(
                        "insert into soege_traef (soegning_id, rang, kilde, overskrift, afstand, uddrag, "
                        "vektor_rang, ord_rang, rrf_score, foer_rang, rerank_score) "
                        "values (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                        (soegning_id, t["rang"], t["kilde"], t["overskrift"], t["afstand"], t["uddrag"],
                         t.get("vektor_rang"), t.get("ord_rang"), t.get("rrf_score"), t.get("foer_rang"),
                         t.get("rerank_score")),
                    )
        finally:
            con.close()
    except Exception as fejl_ved_log:
        logning(f"Kunne ikke skrive søgningen til loggen: {fejl_ved_log!r}")


def log_indlaesning(tabel, antal, embed_model, ms_ialt, frasorteret=None, fejl=None):
    _skriv(
        "insert into indlaesninger (tabel, antal, frasorteret, embed_model, ms_ialt, fejl) "
        "values (%s, %s, %s, %s, %s, %s)",
        (tabel, antal, frasorteret, embed_model, ms_ialt, fejl),
    )


def afbryd_haengende_traces():
    """Ved opstart: spørgsmål, der stadig "kørte", da backenden stoppede, bliver aldrig færdige."""
    _skriv("update traces set status = 'fejl', fejl = 'Afbrudt: backenden blev genstartet, mens spørgsmålet kørte' "
           "where status = 'koerer'")
