"""Kører de fire varianter på de samme spørgsmål og bedømmer dem med de samme dommere.

    docker compose exec app python -m agent_varianter.sammenlign                 # alle fire, 20 dev-spørgsmål
    docker compose exec app python -m agent_varianter.sammenlign --antal 2 --varianter egen pydantic_ai

Hver variant bliver én eval-kørsel (tabellen eval_koersler) med ét trace pr. svar, præcis som evals/koer_svar.py, så
resultaterne kan ses og sammenlignes på siden Evals. Dommerne er de eksisterende og ændres ikke:
    faithfulness og kilder_korrekte (evals/koer_svar.py) og RAG-triaden, answer_correctness og refusal_accuracy
    (evals/efterbedoem.py). Dommermodellen er gemma, en anden modelfamilie end den, der svarer.
Kun dev-sættet. Varianterne kører én ad gangen, med 4 spørgsmål samtidig, så svartiderne er sammenlignelige.
"""

import argparse
import asyncio
import hashlib
import importlib
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor

from openai import OpenAI

from agent_varianter import faelles
from evals.efterbedoem import ALLE, bedoem_koersel
from evals.koer_svar import DOMMER, doem, hent_trace, tjek_kilder
from evals.statistik import bootstrap_ki
from faelles import logning as logdb
from faelles.db import forbind
from faelles.konfiguration import hemmeligheder
from faelles.llm import EMBED_MODEL, OPENROUTER_URL
from faelles.logning import logning

VARIANTER = faelles.MODULER
SAMTIDIGE = 4


async def svar_et(variant, modul, koersel_id, testcase_id, spoergsmaal, adgang):
    """Ét spørgsmål: trace i databasen, svar fra varianten og værktøjskaldene som trin. Returnerer trace-id."""
    async with adgang:
        trace_id = faelles.ny_trace_id()
        logdb.start_trace(trace_id, "eval", "help_desk", spoergsmaal, faelles.MODEL, None, faelles.SYSTEMPROMPT,
                          hashlib.sha256(faelles.SYSTEMPROMPT.encode()).hexdigest()[:12], EMBED_MODEL,
                          eval_koersel_id=koersel_id, testcase_id=testcase_id,
                          soegemetode=faelles.SOEGEMETODE, reranker=faelles.RERANKER)
        start = time.perf_counter()
        try:
            r = await modul.svar(spoergsmaal, trace_id)
        except Exception as fejl:
            logning(f"  {variant} fejlede på {testcase_id}: {fejl!r}")
            logdb.afslut_trace(trace_id, "fejl", round((time.perf_counter() - start) * 1000), fejl=repr(fejl))
            return trace_id, False
        for nr, k in enumerate(r.kald, 1):
            logdb.log_vaerktoejskald(trace_id, nr, nr, None, k.navn, k.argumenter, k.resultat, True, False)
        logdb.afslut_trace(trace_id, "ok", round(r.sekunder * 1000), svar=r.svar,
                           kilder=[f"[{i}] {navn}" for i, navn in enumerate(r.kilder, 1)],
                           antal_vaerktoejskald=r.vaerktoejskald, tokens_ind=r.tokens_ind, tokens_ud=r.tokens_ud,
                           pris_usd=faelles.pris(r))
        return trace_id, True


def koer_variant(con, klient, variant, cases, datasaet):
    modul = importlib.import_module(f"agent_varianter.{VARIANTER[variant]}")
    with con:
        koersel_id = con.execute(
            "insert into eval_koersler (navn, beskrivelse, dataset_version, konfiguration) values (?, ?, ?, ?)",
            (f"agent: {variant}", f"Samme agent i fire frameworks, dev-sættet ({len(cases)} spørgsmål)", datasaet,
             json.dumps({"type": "agent", "orkestrering": variant, "model": faelles.MODEL,
                         "maks_vaerktoejskald": faelles.MAKS_VAERKTOEJSKALD, "maks_tokens": faelles.MAKS_TOKENS,
                         "soegemetode": faelles.SOEGEMETODE, "reranker": faelles.RERANKER, "dommer": DOMMER}))
        ).lastrowid
    logning(f"Kørsel {koersel_id} ({variant}): {len(cases)} spørgsmål ...")

    async def alle():
        adgang = asyncio.Semaphore(SAMTIDIGE)
        return await asyncio.gather(*(svar_et(variant, modul, koersel_id, c["id"], c["input"]["question"], adgang)
                                      for c in cases))
    svar = asyncio.run(alle())

    # Faithfulness og kilder_korrekte, som i evals/koer_svar.py
    with ThreadPoolExecutor(SAMTIDIGE) as pulje:
        traces = [hent_trace(con, t) if ok else None for t, ok in svar]
        domme = list(pulje.map(lambda c, t: doem(klient, c["input"]["question"], t) if t else (None, "Intet svar", 0),
                               cases, traces))
    with con:
        for case, (trace_id, _), trace, (tro, tro_tekst, _) in zip(cases, svar, traces, domme):
            kilder = tjek_kilder(trace, case["expected"]["relevance_grades"]) if trace else (None, "Intet svar")
            for scorer, (score, tekst) in {"faithfulness": (tro, tro_tekst), "kilder_korrekte": kilder}.items():
                con.execute("insert into eval_resultater (koersel_id, testcase_id, trace_id, scorer, score, begrundelse) "
                            "values (?, ?, ?, ?, ?, ?)", (koersel_id, case["id"], trace_id, scorer, score, tekst))
        fejl = sum(not ok for _, ok in svar)
        con.execute("update eval_koersler set status = ?, faerdig = nu() where id = ?",
                    ("fejl" if fejl else "faerdig", koersel_id))
    # RAG-triaden, answer_correctness og refusal_accuracy
    bedoem_koersel(con, klient, koersel_id, ALLE, facit_navn=datasaet)
    return koersel_id


def tabel(con, koersler):
    scorere = ["faithfulness", "context_relevance", "precision_at_5", "answer_relevance", "answer_correctness",
               "kilder_korrekte"]
    print(f"\n{'':<20}" + "".join(f"{v:>20}" for v in koersler))
    for scorer in scorere:
        celler = []
        for kid in koersler.values():
            v = [r[0] for r in con.execute("select score from eval_resultater where koersel_id = ? and scorer = ? "
                                           "and score is not null", (kid, scorer))]
            celler.append(f"{statistics.mean(v):.2f} ({bootstrap_ki(v)[1]:.2f}-{bootstrap_ki(v)[2]:.2f})" if v else "-")
        print(f"{scorer:<20}" + "".join(f"{c:>20}" for c in celler))
    for navn, sql, fmt in [
        ("værktøjskald", "avg(antal_vaerktoejskald)", "{:.1f}"), ("tokens ind", "avg(tokens_ind)", "{:.0f}"),
        ("tokens ud", "avg(tokens_ud)", "{:.0f}"), ("pris pr. svar $", "avg(pris_usd)", "{:.5f}"),
        ("fejl", "sum(status != 'ok')", "{:.0f}")]:
        celler = [fmt.format(con.execute(f"select {sql} from traces where eval_koersel_id = ?", (kid,)).fetchone()[0] or 0)
                  for kid in koersler.values()]
        print(f"{navn:<20}" + "".join(f"{c:>20}" for c in celler))
    celler = []
    for kid in koersler.values():
        ms = [r[0] for r in con.execute("select ms_ialt from traces where eval_koersel_id = ? and status = 'ok'", (kid,))]
        celler.append(f"{statistics.median(ms) / 1000:.1f}" if ms else "-")
    print(f"{'svartid, median s':<20}" + "".join(f"{c:>20}" for c in celler))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--antal", type=int, default=20)
    parser.add_argument("--varianter", nargs="+", choices=list(VARIANTER), default=list(VARIANTER))
    parser.add_argument("--datasaet", default="helpdesk-v0.2")
    args = parser.parse_args()

    valgte = {tc for tc, _ in faelles.spoergsmaal(args.datasaet, args.antal)}
    sti = faelles.Path(faelles.__file__).resolve().parent.parent / "evals" / "datasaet" / f"{args.datasaet}.jsonl"
    cases = [c for c in map(json.loads, sti.read_text(encoding="utf-8").splitlines()) if c["id"] in valgte]
    klient = OpenAI(base_url=OPENROUTER_URL, api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=180)
    con = forbind()
    try:
        koersler = {v: koer_variant(con, klient, v, cases, args.datasaet) for v in args.varianter}
        tabel(con, koersler)
    finally:
        con.close()
    print("\nKørslerne kan ses på http://localhost:7864/evals")


if __name__ == "__main__":
    main()
