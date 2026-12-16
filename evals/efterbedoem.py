"""Bedømmer svarene i kørsler, der allerede er kørt, med flere scorere. Der stilles ingen nye spørgsmål: svar og kilder
hentes i loggen (traces), så kun dommeren koster noget.

    docker compose run --rm app python -m evals.efterbedoem 26 27 28 29
    docker compose run --rm app python -m evals.efterbedoem 26 27 28 29 --scorere answer_correctness --facit helpdesk-udkast3

Scorerne står i evals/scorere.py. En scorer, der allerede findes for et svar, springes over, så scriptet kan køres igen. --forfra sletter de valgte
scoreres gamle resultater i kørslerne først (fx når facit er godkendt).

--facit vælger datasættet med nøglefakta og forventet adfærd (til answer_correctness og refusal_accuracy). Uden --facit
bruges kørslens eget datasæt. Er facit et udkast, der ikke er godkendt, står det i kørslens konfiguration
("efterbedoemt"), og siderne viser "facit: udkast" ved tallet.
"""

import argparse
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor

from openai import OpenAI

from evals import scorere as s
from evals.koer_soegning import MAPPE
from evals.koer_svar import DOMMER, SAMTIDIGE, hent_trace
from evals.statistik import bootstrap_ki
from faelles.db import forbind
from faelles.konfiguration import hemmeligheder
from faelles.llm import OPENROUTER_URL
from faelles.logning import logning

TRIADE = ["context_relevance", "precision_at_5", "answer_relevance"]
MOD_FACIT = ["answer_correctness", "refusal_accuracy"]
ALLE = TRIADE + MOD_FACIT
# Giver kun mening, når der findes et svar i videnbasen (facit: answer). Refusal Accuracy og Answer Relevance måles på alle
KUN_SVAR = {"context_relevance", "precision_at_5", "answer_correctness"}
RUBRIKKER = {"context_relevance": s.RUBRIK_KONTEKST, "answer_relevance": s.RUBRIK_RELEVANS,
             "answer_correctness": s.RUBRIK_KORREKTHED, "refusal_accuracy": s.RUBRIK_ADFAERD}


def laes_datasaet(navn):
    return {c["id"]: c for c in map(json.loads, (MAPPE / f"{navn}.jsonl").read_text(encoding="utf-8").splitlines())}


def facit_godkendt(case):
    """Er nøglefakta og adfærd godkendt? Af et menneske eller af en anden model end den, der skrev udkastet"""
    return bool(case.get("expected", {}).get("key_facts_approved")) and case.get("approved") in ("enkeltvis", "samlet", "model")


def bedoem(klient, con_fabrik, scorer, case, facit_case, trace_id):
    """Returnerer (score, begrundelse, pris) for én scorer på ét svar."""
    con = con_fabrik()
    try:
        trace = hent_trace(con, trace_id)
        spoergsmaal = case["input"]["question"]
        if scorer == "context_relevance":
            return s.context_relevance(klient, spoergsmaal, trace)
        if scorer == "precision_at_5":
            return (*s.precision_at_5(con, trace_id, case["expected"]["relevance_grades"]), 0)
        if scorer == "answer_relevance":
            return s.answer_relevance(klient, spoergsmaal, trace["svar"])
        forventet = facit_case["expected"]
        if scorer == "answer_correctness":
            return s.answer_correctness(klient, spoergsmaal, trace["svar"], forventet.get("key_facts") or [])
        if scorer == "refusal_accuracy":
            return s.refusal_accuracy(klient, spoergsmaal, trace["svar"], forventet["behavior"])
        raise ValueError(f"ukendt scorer {scorer}")
    finally:
        con.close()


def bedoem_koersel(con, klient, koersel_id, scorere=ALLE, facit_navn=None, forfra=False):
    """Tilføjer de scorere, der mangler, til en kørsel. Bruges af main() og af koer_svar.py efter en ny kørsel."""
    raekke = con.execute("select navn, dataset_version from eval_koersler where id = ?", (koersel_id,)).fetchone()
    if not raekke:
        raise SystemExit(f"Ingen kørsel med id {koersel_id}")
    navn, datasaet = raekke
    if forfra:  # fx når facit er godkendt: bedøm igen med de samme scorere
        with con:
            con.execute("delete from eval_resultater where koersel_id = ? and scorer in (select value from json_each(?))",
                        (koersel_id, json.dumps(list(scorere))))
    cases = laes_datasaet(datasaet)
    facit_navn = facit_navn or datasaet
    facit = laes_datasaet(facit_navn)
    svar = con.execute("select distinct testcase_id, trace_id from eval_resultater where koersel_id = ? "
                       "and trace_id is not null", (koersel_id,)).fetchall()
    findes = {(t, sc) for t, sc in con.execute("select testcase_id, scorer from eval_resultater where koersel_id = ?",
                                               (koersel_id,))}
    mangler_facit = sorted({tc for tc, _ in svar if tc not in facit and any(sc in MOD_FACIT for sc in scorere)})
    if mangler_facit:
        raise SystemExit(f"{facit_navn} mangler cases: {', '.join(mangler_facit)}")
    adfaerd = {tc: (facit.get(tc) or cases[tc])["expected"]["behavior"] for tc, _ in svar}
    opgaver = [(sc, tc, tr) for tc, tr in svar for sc in scorere
               if (tc, sc) not in findes and not (sc in KUN_SVAR and adfaerd[tc] != "answer")]
    logning(f"Kørsel {koersel_id} ({navn}): {len(opgaver)} bedømmelser ({', '.join(scorere)}) ...")
    with ThreadPoolExecutor(SAMTIDIGE) as pulje:
        domme = list(pulje.map(lambda o: bedoem(klient, forbind, o[0], cases[o[1]], facit.get(o[1]), o[2]), opgaver))
    with con:
        for (scorer, tc, tr), (score, tekst, _) in zip(opgaver, domme):
            con.execute("insert into eval_resultater (koersel_id, testcase_id, trace_id, scorer, score, begrundelse) "
                        "values (?, ?, ?, ?, ?, ?)", (koersel_id, tc, tr, scorer, score, tekst))
        for scorer in scorere:
            oplysninger = {"dommer": DOMMER if scorer in RUBRIKKER else None,
                           "rubrik_sha256": hashlib.sha256(RUBRIKKER[scorer].encode()).hexdigest()[:12]
                           if scorer in RUBRIKKER else None}
            if scorer in MOD_FACIT:
                brugt = [facit[tc] for _, tc, _ in opgaver if tc in facit] or list(facit.values())
                oplysninger |= {"facit": facit_navn, "godkendt": all(facit_godkendt(c) for c in brugt),
                                # Hvem godkendte? Fx ["fable-5.2", "menneske"]. Siderne viser det ved tallet
                                "godkendt_af": sorted({c["expected"].get("key_facts_reviewer", "menneske") for c in brugt})}
            con.execute("update eval_koersler set konfiguration = json_set(coalesce(konfiguration, '{}'), ?, json(?)) "
                        "where id = ?", (f"$.efterbedoemt.{scorer}", json.dumps(oplysninger), koersel_id))
    fejl = [t for _, t, _ in domme if str(t).startswith("Dommeren fejlede")]
    for scorer in scorere:
        v = [r[0] for r in con.execute("select score from eval_resultater where koersel_id = ? and scorer = ? "
                                       "and score is not null", (koersel_id, scorer))]
        if v:
            g, n, o = bootstrap_ki(v)
            print(f"  {koersel_id} {scorer:<19}{g:.2f} ({n:.2f}-{o:.2f}), {len(v)} svar")
    print(f"  dommerens pris ${sum(d[2] for d in domme):.4f}" + (f", ADVARSEL: {len(fejl)} fejlede" if fejl else ""))
    return fejl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("koersler", type=int, nargs="+")
    parser.add_argument("--scorere", nargs="+", choices=ALLE, default=TRIADE)
    parser.add_argument("--facit", help="Datasæt med nøglefakta og adfærd, fx helpdesk-udkast3")
    parser.add_argument("--forfra", action="store_true", help="Slet kørslernes gamle resultater for de valgte scorere først")
    args = parser.parse_args()
    klient = OpenAI(base_url=OPENROUTER_URL, api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=180)
    con = forbind()
    try:
        for koersel_id in args.koersler:
            bedoem_koersel(con, klient, koersel_id, args.scorere, args.facit, args.forfra)
    finally:
        con.close()


if __name__ == "__main__":
    main()
