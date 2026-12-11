"""Trin 4: Eval af SØGNINGEN ALENE. Måler, om de rigtige sager bliver fundet, uden at spørge sprogmodellen.

Hvert testspørgsmål sendes direkte til søgningen, som det står. (I chatten omformulerer modellen det først. Det
måles ikke her, så en ændring i scoren kan kun komme fra søgningen.)

    docker compose run --rm app python -m evals.koer_soegning helpdesk-udkast2                  # alle fire, udviklingssættet
    docker compose run --rm app python -m evals.koer_soegning helpdesk-v0.1 --split test        # kun til sidst!
    docker compose run --rm app python -m evals.koer_soegning helpdesk-v0.1 --kun hybrid

Scorere (0 til 1, regnet pr. spørgsmål):
    recall_at_5       andel af de relevante sager, der er i top 5
    recall_loft_at_5  det samme, men delt med højst 5. Har et spørgsmål 12 relevante sager, er der kun plads til 5
                      i top 5, så almindelig recall kan højst blive 5/12. Her er 1 altid det bedst mulige
    hit_at_5          1, hvis mindst én relevant sag er i top 5, ellers 0
    mrr               1 / pladsen for den første relevante sag blandt de 20 hentede (0, hvis ingen)
    recall_at_20      andel af de relevante, der overhovedet blev hentet. Loftet for, hvad en reranker kan redde

"Relevant" er kernesagerne (relevant_doc_ids). Nære varianter tæller hverken for eller imod, men vises i forklaringen.
Spørgsmål uden kernesager (refuse og clarify) har intet at finde og måles ikke her.
"""

import argparse
import hashlib
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from psycopg2.extras import Json

from evals.statistik import bootstrap_ki, parret
from faelles import soegning
from faelles.db import forbind
from faelles.llm import EMBED_MODEL
from faelles.logning import log_soegning, logning

MAPPE = Path(__file__).resolve().parent / "datasaet"
TABEL = "helpdesk_sager"
K = 5
SAMTIDIGE = 4
FORSOEG = 3
RERANKER = next(iter(soegning.RERANKERE))
KOMBINATIONER = {
    "vektor": ("vektor", None),  # baseline: det, systemet gør i dag
    "hybrid": ("hybrid", None),
    "vektor+reranker": ("vektor", RERANKER),
    "hybrid+reranker": ("hybrid", RERANKER),
}
BASELINE = "vektor"


def scor(fundet, relevante):
    """fundet: sagsid'er i rækkefølge. relevante: facit."""
    relevante = set(relevante)
    top = sum(s in relevante for s in fundet[:K])
    foerste = next((i for i, s in enumerate(fundet, start=1) if s in relevante), None)
    return {
        "recall_at_5": top / len(relevante),
        "recall_loft_at_5": top / min(K, len(relevante)),
        "hit_at_5": float(top > 0),
        "mrr": 1 / foerste if foerste else 0.0,
        "recall_at_20": sum(s in relevante for s in fundet) / len(relevante),
    }


def forklar(fundet, relevante, grader):
    """Vises, når man klikker på en score i Angular."""
    linjer = [f"{i}. {s} {'✓ kernesag' if s in relevante else '~ nær variant' if s in grader else '✗'}" for i, s in enumerate(fundet[:K], start=1)]
    for s in relevante:
        if s not in fundet[:K]:
            linjer.append(f"Ikke i top {K}: {s} " + (f"(plads {fundet.index(s) + 1})" if s in fundet else "(slet ikke hentet)"))
    return "\n".join(linjer)


def koer_case(case, metode, reranker, koersel_id):
    """Returnerer (fundne sagsid'er, fejl). Hver søgning logges i soegninger, også når den fejler."""
    spoergsmaal = case["input"]["question"]
    for forsoeg in range(1, FORSOEG + 1):
        start = time.time()
        faelles = dict(soegemetode=metode, reranker=reranker, eval_koersel_id=koersel_id, testcase_id=case["id"])
        try:
            kandidater, maalinger = soegning.soeg(TABEL, spoergsmaal, K, metode=metode, reranker=reranker)
        except Exception as fejl:
            log_soegning(None, "eval_soegning", spoergsmaal, K, EMBED_MODEL, round((time.time() - start) * 1000),
                         fejl=repr(fejl), **faelles)
            if forsoeg == FORSOEG:
                return None, repr(fejl)
            time.sleep(2 * forsoeg)
            continue
        log_soegning(
            None, "eval_soegning", spoergsmaal, K, EMBED_MODEL, round((time.time() - start) * 1000), maalinger=maalinger,
            traef=[{"rang": i, "kilde": k["raekke"][0], "overskrift": f"{k['raekke'][1]} > {k['raekke'][2]}",
                    "afstand": round(k["afstand"], 4), "uddrag": k["raekke"][3][:500],
                    **{f: k[f] for f in ("vektor_rang", "ord_rang", "rrf_score", "foer_rang", "rerank_score")}}
                   for i, k in enumerate(kandidater, start=1)],
            **faelles,
        )
        return [k["raekke"][0] for k in kandidater], None


def koer(con, navn, maerkat, cases, datasaet, split, filhash, antal_indekseret):
    metode, reranker = KOMBINATIONER[navn]
    konfiguration = {
        "type": "soegning alene", "split": split, "soegemetode": metode, "reranker": soegning.RERANKERE.get(reranker),
        "embed_model": EMBED_MODEL, "k": K, "hentet": soegning.HENT, "rrf_k": soegning.RRF_K if metode == "hybrid" else None,
        "indekserede_sager": antal_indekseret, "datasaet_sha256": filhash,
    }
    with con, con.cursor() as cur:
        cur.execute(
            "insert into eval_koersler (navn, beskrivelse, dataset_version, konfiguration) values (%s, %s, %s, %s) returning id",
            (f"{navn} · {maerkat}" if maerkat else navn, f"Søgning alene, {split}-sættet ({len(cases)} cases med facit)", datasaet, Json(konfiguration)),
        )
        koersel_id = cur.fetchone()[0]
    try:
        with ThreadPoolExecutor(SAMTIDIGE) as pulje:
            svar = list(pulje.map(lambda c: koer_case(c, metode, reranker, koersel_id), cases))
        resultater = {}
        with con, con.cursor() as cur:
            for case, (fundet, fejl) in zip(cases, svar):
                relevante = case["expected"]["relevant_doc_ids"]
                # En fejlet søgning får score null, ikke 0: den siger noget om netværket, ikke om søgemetoden
                scorer = scor(fundet, relevante) if fejl is None else dict.fromkeys(scor([], relevante))
                tekst = forklar(fundet, relevante, case["expected"].get("relevance_grades", {})) if fejl is None else f"Søgningen fejlede: {fejl}"
                for s, v in scorer.items():
                    cur.execute("insert into eval_resultater (koersel_id, testcase_id, scorer, score, begrundelse) "
                                "values (%s, %s, %s, %s, %s)", (koersel_id, case["id"], s, v, tekst))
                if fejl is None:
                    resultater[case["id"]] = scorer
            fejlede = len(cases) - len(resultater)
            cur.execute("update eval_koersler set status = %s, faerdig = now() where id = %s",
                        ("fejl" if fejlede else "faerdig", koersel_id))
    except BaseException:
        with con, con.cursor() as cur:
            cur.execute("update eval_koersler set status = 'fejl', faerdig = now() where id = %s", (koersel_id,))
        raise
    if fejlede:
        logning(f"  ADVARSEL: {fejlede} af {len(cases)} søgninger fejlede i '{navn}'. Kørslen er markeret som fejl")
    return resultater


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("datasaet", help="Navnet på filen i evals/datasaet uden .jsonl, fx helpdesk-v0.1")
    parser.add_argument("--split", choices=["dev", "test", "alle"], default="dev")
    parser.add_argument("--kun", choices=list(KOMBINATIONER), nargs="+", help="Kør kun nogle af kombinationerne")
    parser.add_argument("--maerkat", help="Føjes til kørslens navn, fx '706 sager', når andet end søgemetoden er ændret")
    args = parser.parse_args()

    indhold = (MAPPE / f"{args.datasaet}.jsonl").read_bytes()
    alle = [json.loads(linje) for linje in indhold.decode("utf-8").splitlines() if linje.strip()]
    cases = [c for c in alle if c["status"] == "active" and c["expected"]["relevant_doc_ids"]
             and args.split in ("alle", c["split"])]
    if not cases:
        raise SystemExit("Ingen cases med facit i det valgte udsnit.")

    con = forbind()
    try:
        with con, con.cursor() as cur:
            cur.execute(f"select sagsid from {TABEL}")
            indekserede = {r[0] for r in cur.fetchall()}
        # Peger facit på en sag, der er forsvundet ved en genindlæsning, ville søgningen blive straffet uretfærdigt
        vaek = {s for c in cases for s in c["depends_on"]} - indekserede
        if vaek:
            raise SystemExit(f"Facit peger på sager, der ikke er i indekset længere: {', '.join(sorted(vaek))}")

        ikke_godkendt = sum(not c["reviewed"] for c in cases)
        logning(f"{args.datasaet}, {args.split}: {len(cases)} cases"
                + (f". FORELØBIGT FACIT: {ikke_godkendt} cases er ikke godkendt af et menneske" if ikke_godkendt else ""))
        resultater = {}
        for navn in args.kun or KOMBINATIONER:
            logning(f"Kører {navn} ...")
            resultater[navn] = koer(con, navn, args.maerkat, cases, args.datasaet, args.split,
                                    hashlib.sha256(indhold).hexdigest()[:12], len(indekserede))
    finally:
        con.close()

    scorere = list(scor([], ["x"]))
    print("\nGennemsnit med 95 %-konfidensinterval")
    print(f"{'':<18}" + "".join(f"{s:<21}" for s in scorere))
    for navn, res in resultater.items():
        if res:
            celler = [bootstrap_ki([r[s] for r in res.values()]) for s in scorere]
            print(f"{navn:<18}" + "".join(f"{f'{g:.2f} ({n:.2f}-{o:.2f})':<21}" for g, n, o in celler))

    if BASELINE in resultater and len(resultater) > 1:
        print(f"\nForskel fra '{BASELINE}', målt på de samme cases")
        for navn, res in resultater.items():
            ids = sorted(res.keys() & resultater[BASELINE].keys())
            if navn == BASELINE or not ids:
                continue
            print(navn)
            for s in scorere:
                f = parret([resultater[BASELINE][i][s] for i in ids], [res[i][s] for i in ids])
                print(f"  {s:<18}{f['forskel']:+.3f} ({f['nedre']:+.3f} til {f['oevre']:+.3f})  p={f['p']:.3f}  "
                      f"{f['bedre']} bedre, {f['vaerre']} værre")
    print("\nSe hver case på http://localhost:7864/evals")


if __name__ == "__main__":
    main()
