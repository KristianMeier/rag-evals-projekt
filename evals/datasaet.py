"""Eksporterer de gennemgåede kandidater til et golden dataset som JSONL (skemaet i håndbogens bilag A).

    docker compose run --rm app python -m evals.datasaet --udkast         # Claudes forslag, hvor du ikke har taget stilling
    docker compose run --rm app python -m evals.datasaet --version v0.1   # kræver, at du har gennemgået alt

Udkastet hedder helpdesk-udkast og er kun til at prøve eval-scriptet med. En version overskrives aldrig:
er der rettet i facit, laves en ny version, så gamle scorer stadig kan forklares.

Opdeling: hver kategori deles ligeligt mellem dev (bruges til at justere) og test (gemmes til sidst). Næsten
ens spørgsmål holdes på samme side, så testsættet ikke lækker ind i justeringen.
"""

import argparse
import json
import random
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np

from faelles.db import forbind
from faelles.llm import embed
from faelles.logning import logning

MAPPE = Path(__file__).resolve().parent / "datasaet"
SCORERE = ["recall_at_5", "recall_loft_at_5", "hit_at_5", "mrr", "recall_at_20"]
SEED = 42
NAESTEN_ENS = 0.85  # cosinus-lighed mellem to spørgsmål, før de holdes på samme side


def hent_kandidater():
    con = forbind()
    try:
        with con, con.cursor() as cur:
            cur.execute("select id, kilde_sagsid, kategori, spoergsmaal, trace_id, claude_note, note "
                        "from kandidater order by id")
            kandidater = [dict(zip(("id", "kilde", "kategori", "spoergsmaal", "trace_id", "claude_note", "note"), r))
                          for r in cur.fetchall()]
            cur.execute("select kandidat_id, sagsid, relevant, claude_relevant from kandidat_pool "
                        "order by kandidat_id, claude_rang nulls last, sagsid")
            pool = defaultdict(list)
            for kid, sagsid, dig, claude in cur.fetchall():
                pool[kid].append((sagsid, dig, claude))
    finally:
        con.close()
    for k in kandidater:
        k["pool"] = pool[k["id"]]
    return kandidater


def grupper(kandidater):
    """Næsten ens spørgsmål får samme gruppe (union-find over par med høj lighed)."""
    v = np.array(embed([k["spoergsmaal"] for k in kandidater]))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    lighed = v @ v.T
    gruppe = list(range(len(kandidater)))
    for i in range(len(kandidater)):
        for j in range(i):
            if lighed[i, j] >= NAESTEN_ENS:
                logning(f"  Næsten ens ({lighed[i, j]:.2f}), holdes sammen: {kandidater[j]['id']} og {kandidater[i]['id']}")
                gammel, ny = gruppe[i], gruppe[j]
                gruppe = [ny if g == gammel else g for g in gruppe]
    return gruppe


def del_op(kandidater):
    """{kandidat-id: dev | test}. Hver gruppe lægges, hvor dens kategorier har færrest, så begge dele dækker alt."""
    samlet = defaultdict(list)
    for k, g in zip(kandidater, grupper(kandidater)):
        samlet[g].append(k)
    raekkefoelge = list(samlet.values())
    random.Random(SEED).shuffle(raekkefoelge)
    raekkefoelge.sort(key=len, reverse=True)  # store grupper først; de er sværest at placere
    antal, split = Counter(), {}
    for medlemmer in raekkefoelge:
        def fyldt(side):
            return sum(antal[side, k["kategori"]] for k in medlemmer), antal[side]
        side = min(("dev", "test"), key=fyldt)
        for k in medlemmer:
            split[k["id"]] = side
            antal[side, k["kategori"]] += 1
            antal[side] += 1
    return split


def main():
    parser = argparse.ArgumentParser()
    valg = parser.add_mutually_exclusive_group(required=True)
    valg.add_argument("--version", help="Fx v0.1. Kræver, at alle sager i poolen er bekræftet eller rettet af dig")
    valg.add_argument("--udkast", action="store_true", help="Brug Claudes forslag, hvor du ikke har taget stilling")
    args = parser.parse_args()

    kandidater = hent_kandidater()
    if not kandidater:
        raise SystemExit("Ingen kandidater. Kør evals.kandidater først.")
    uden_claude = [k["id"] for k in kandidater if any(dig is None and c is None for _, dig, c in k["pool"])]
    if uden_claude:
        raise SystemExit(f"Hverken du eller Claude har vurderet alle sager for: {', '.join(uden_claude)}")
    mangler = [k["id"] for k in kandidater if any(dig is None for _, dig, _ in k["pool"])]
    if args.version and mangler:
        raise SystemExit(f"Du mangler at gennemgå sager i {len(mangler)} kandidater: {', '.join(mangler)}")

    navn = "helpdesk-udkast" if args.udkast else f"helpdesk-{args.version}"
    sti = MAPPE / f"{navn}.jsonl"
    if args.version and sti.exists():
        raise SystemExit(f"{sti.name} findes allerede. Vælg et nyt versionsnummer i stedet for at overskrive.")

    split = del_op(kandidater)
    linjer = []
    for k in kandidater:
        # Dit mærke vinder altid over Claudes
        relevante = [s for s, dig, claude in k["pool"] if (dig if dig is not None else claude)]
        linjer.append({
            "id": f"helpdesk-{k['id']}",
            # Foreløbig inddeling, indtil taksonomien er lavet ud fra noterne
            "category": "happy_path" if relevante else "edge_case",
            "subcategory": k["kategori"] if relevante else "unanswerable",
            "input": {"question": k["spoergsmaal"]},
            "expected": {"behavior": "answer" if relevante else "refuse", "relevant_doc_ids": relevante},
            "scorers": SCORERE if relevante else ["refusal"],
            "source": "production",
            "reviewed": k["id"] not in mangler,
            "severity": "medium",
            "split": split[k["id"]],
            "status": "active",
            "depends_on": relevante,
            "added": date.today().isoformat(),
            "trace_id": k["trace_id"] or "",
            "notes": k["note"] or k["claude_note"] or f"Frasorteret sag {k['kilde']} ({k['kategori']}).",
        })
    MAPPE.mkdir(exist_ok=True)
    sti.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in linjer), encoding="utf-8", newline="\n")

    logning(f"{len(linjer)} cases skrevet til evals/datasaet/{sti.name}")
    for side in ("dev", "test"):
        cases = [c for c in linjer if c["split"] == side]
        refuse = sum(c["expected"]["behavior"] == "refuse" for c in cases)
        logning(f"  {side}: {len(cases)} cases ({len(cases) - refuse} med facit til søgning, {refuse} uden svar)")
    if mangler:
        logning(f"  UDKAST: {len(mangler)} af {len(linjer)} cases bygger helt eller delvist på Claudes forslag, som du ikke har bekræftet")


if __name__ == "__main__":
    main()
