"""Eksporterer de gennemgåede kandidater til et golden dataset som JSONL (skemaet i håndbogens bilag A).

    docker compose run --rm app python -m evals.datasaet --udkast         # Claudes forslag, hvor du ikke har taget stilling
    docker compose run --rm app python -m evals.datasaet --version v0.1   # kræver, at du har gennemgået alt
    docker compose run --rm app python -m evals.datasaet --version v0.1 --godkend-samlet   # godkend Claudes forslag under ét

Feltet "approved" viser, hvordan en case er godkendt: "model" (et nyt spørgsmål, hvor en model har godkendt adfærden),
"enkeltvis" (hver sag set af dig) eller "samlet" (Claudes forslag
accepteret uden enkeltgennemgang). "reviewed" er kun sandt for de første, så man altid kan se, hvad facit bygger på.

Udkast hedder helpdesk-udkast2, -udkast3 ... og er kun til foreløbige målinger. En fil overskrives aldrig:
er der rettet i facit, laves en ny, så gamle scorer stadig kan forklares.

Facit: relevant_doc_ids er kun kernesagerne (grad 2), og det er dem, scorerne regnes på. Nære varianter og
delvise løsninger (grad 1) står i relevance_grades. Uden kernesager er den rigtige adfærd enten
refuse (klart spørgsmål, men et hul i videnbasen) eller clarify (for vagt, så systemet skal spørge ind).

Nøglefakta (fra v0.2): expected.key_facts er det, et rigtigt svar skal indeholde (facit til answer_correctness).
Claude skriver et udkast, og du godkender hvert faktum på Gennemgang-siden. Et udkast tager alle, der ikke er afvist;
en version kun dem, du har godkendt. expected.key_facts_approved siger, om alle er godkendt af dig.

Opdeling: hver kategori deles ligeligt mellem dev (bruges til at justere) og test (gemmes til sidst). Næsten
ens spørgsmål og spørgsmål med fælles kernesager holdes på samme side, så testsættet ikke lækker ind i
justeringen. Siden gemmes i databasen (kandidater.split), så et spørgsmål aldrig skifter side senere.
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
        kandidater = [dict(zip(("id", "kilde", "kategori", "spoergsmaal", "trace_id", "claude_note", "note",
                                "behavior", "claude_behavior", "split", "facit_af"), r))
                      for r in con.execute("select id, kilde_sagsid, kategori, spoergsmaal, trace_id, claude_note, "
                                           "note, behavior, claude_behavior, split, facit_af from kandidater order by id")]
        pool = defaultdict(list)
        for kid, sagsid, dig, claude in con.execute("select kandidat_id, sagsid, grad, claude_grad from kandidat_pool "
                                                    "order by kandidat_id, claude_rang nulls last, sagsid"):
            pool[kid].append((sagsid, dig, claude))
        fakta = defaultdict(list)
        for kid, tekst, status in con.execute("select kandidat_id, tekst, status from noeglefakta order by kandidat_id, nr"):
            fakta[kid].append((tekst, status))
    finally:
        con.close()
    for k in kandidater:
        k["pool"] = pool[k["id"]]
        k["fakta"] = fakta[k["id"]]
        # Dit mærke vinder altid over Claudes
        k["grader"] = {s: dig if dig is not None else claude for s, dig, claude in k["pool"]}
        k["kerne"] = [s for s, g in k["grader"].items() if g == 2]
    return kandidater


def grupper(kandidater):
    """Spørgsmål, der ligner hinanden eller deler en kernesag, får samme gruppe."""
    v = np.array(embed([k["spoergsmaal"] for k in kandidater]))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    lighed = v @ v.T
    gruppe = list(range(len(kandidater)))
    for i in range(len(kandidater)):
        for j in range(i):
            faelles = set(kandidater[i]["kerne"]) & set(kandidater[j]["kerne"])
            if lighed[i, j] >= NAESTEN_ENS or faelles:
                logning(f"  Holdes sammen: {kandidater[j]['id']} og {kandidater[i]['id']} "
                        f"(lighed {lighed[i, j]:.2f}, {len(faelles)} fælles kernesager)")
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
    split = {k["id"]: k["split"] for k in kandidater if k["split"]}
    antal = Counter(split.values())
    antal.update((k["split"], k["kategori"]) for k in kandidater if k["split"])
    for medlemmer in raekkefoelge:
        sider = {split[k["id"]] for k in medlemmer if k["id"] in split}
        if len(sider) > 1:  # facit er ændret, efter siderne blev valgt. At flytte et testspørgsmål ville være værre
            logning(f"  ADVARSEL: {', '.join(k['id'] for k in medlemmer)} hører sammen, men ligger på hver sin side")

        def fyldt(side):
            return sum(antal[side, k["kategori"]] for k in medlemmer), antal[side]
        side = sider.pop() if sider else min(("dev", "test"), key=fyldt)
        for k in medlemmer:
            if k["id"] not in split:
                split[k["id"]] = side
                antal[side, k["kategori"]] += 1
                antal[side] += 1
    return split


def gem_split(split):
    con = forbind()
    try:
        with con:
            for kid, side in split.items():
                con.execute("update kandidater set split = ? where id = ? and split is null", (side, kid))
    finally:
        con.close()


def main():
    parser = argparse.ArgumentParser()
    valg = parser.add_mutually_exclusive_group(required=True)
    valg.add_argument("--version", help="Fx v0.1. Kræver, at alle sager i poolen er bekræftet eller rettet af dig")
    valg.add_argument("--udkast", action="store_true", help="Brug Claudes forslag, hvor du ikke har taget stilling")
    parser.add_argument("--godkend-samlet", action="store_true", help="Sammen med --version: godkend Claudes forslag under ét, hvor du ikke selv har taget stilling")
    args = parser.parse_args()
    if args.godkend_samlet and not args.version:
        parser.error("--godkend-samlet bruges sammen med --version")

    kandidater = hent_kandidater()
    if not kandidater:
        raise SystemExit("Ingen kandidater. Kør evals.kandidater først.")
    uden_claude = [k["id"] for k in kandidater if any(dig is None and c is None for _, dig, c in k["pool"])]
    if uden_claude:
        raise SystemExit(f"Hverken du eller Claude har vurderet alle sager for: {', '.join(uden_claude)}")
    # Mangler din stillingtagen: en sag i poolen, du ikke har mærket, eller et nyt spørgsmål uden pool, hvor du ikke har valgt adfærd
    mangler = [k["id"] for k in kandidater if any(dig is None for _, dig, _ in k["pool"]) or (not k["pool"] and not k["behavior"])]
    if args.version and mangler and not args.godkend_samlet:
        raise SystemExit(f"Du mangler at gennemgå sager i {len(mangler)} kandidater: {', '.join(mangler)}")

    # Uden kernesager skal det være afgjort, om systemet skal sige fra eller spørge ind
    for k in kandidater:
        k["adfaerd"] = "answer" if k["kerne"] else (k["behavior"] or k["claude_behavior"])
    uafklaret = [k["id"] for k in kandidater if k["adfaerd"] not in (("answer",) if k["kerne"] else ("refuse", "clarify"))
                 or (args.version and not args.godkend_samlet and not k["kerne"] and not k["behavior"])]
    if uafklaret:
        raise SystemExit("Ingen kernesager, så vælg 'Sig fra' eller 'Spørg ind' på Gennemgang-siden for: " + ", ".join(uafklaret))

    nr = 2
    while args.udkast and (MAPPE / f"helpdesk-udkast{nr}.jsonl").exists():
        nr += 1
    sti = MAPPE / (f"helpdesk-udkast{nr}.jsonl" if args.udkast else f"helpdesk-{args.version}.jsonl")
    if sti.exists():
        raise SystemExit(f"{sti.name} findes allerede. Vælg et nyt versionsnummer i stedet for at overskrive.")

    # Nøglefakta: en version tager kun godkendte, og alle skal være vurderet. Et udkast tager alt, der ikke er afvist
    for k in kandidater:
        k["noeglefakta"] = [t for t, st in k["fakta"] if st == "godkendt" or (args.udkast and st == "forslag")]
        k["fakta_godkendt"] = bool(k["fakta"]) and all(st != "forslag" for _, st in k["fakta"])
    uvurderet = [k["id"] for k in kandidater if k["adfaerd"] == "answer" and k["fakta"] and not k["fakta_godkendt"]]
    if args.version and uvurderet:
        raise SystemExit(f"Nøglefakta mangler at blive godkendt eller afvist for {len(uvurderet)} kandidater: {', '.join(uvurderet)}")

    split = del_op(kandidater)
    linjer = []
    for k in kandidater:
        relevante, adfaerd = k["kerne"], k["adfaerd"]
        grader = {s: g for s, g in k["grader"].items() if g}
        linjer.append({
            "id": f"helpdesk-{k['id']}",
            # Foreløbig inddeling, indtil taksonomien er lavet ud fra noterne
            "category": "happy_path" if relevante else "edge_case",
            "subcategory": {"answer": k["kategori"], "refuse": "unanswerable", "clarify": "ambiguous"}[adfaerd],
            "input": {"question": k["spoergsmaal"]},
            "expected": {"behavior": adfaerd, "relevant_doc_ids": relevante, "relevance_grades": grader,
                         "key_facts": k["noeglefakta"] if adfaerd == "answer" else [],
                         # Adfærd uden kernesager skal også være valgt af dig (behavior), ellers er det Claudes forslag
                         "key_facts_approved": k["fakta_godkendt"] if adfaerd == "answer"
                         else bool(k["behavior"]) or bool(args.version and args.godkend_samlet),
                         # Hvem der har godkendt nøglefakta og adfærd: "menneske" eller en model (fx "fable-5.2")
                         "key_facts_reviewer": k["facit_af"] or "menneske"},
            "scorers": ({"answer": SCORERE + (["answer_correctness"] if k["noeglefakta"] else []),
                         "refuse": ["refusal_accuracy"], "clarify": ["refusal_accuracy"]}[adfaerd]),
            "source": "production",
            "reviewed": k["id"] not in mangler,
            # "model": et nyt spørgsmål uden sager, hvor en model har godkendt adfærden
            "approved": ("model" if not k["pool"] and k["facit_af"] else "enkeltvis") if k["id"] not in mangler
                        else "samlet" if args.godkend_samlet else None,
            "severity": "medium",
            "split": split[k["id"]],
            "status": "active",
            "depends_on": list(grader),
            "added": date.today().isoformat(),
            "trace_id": k["trace_id"] or "",
            "notes": k["note"] or k["claude_note"] or f"Frasorteret sag {k['kilde']} ({k['kategori']}).",
        })
    gem_split(split)
    MAPPE.mkdir(exist_ok=True)
    sti.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in linjer), encoding="utf-8", newline="\n")

    logning(f"{len(linjer)} cases skrevet til evals/datasaet/{sti.name}")
    for side in ("dev", "test"):
        cases = [c for c in linjer if c["split"] == side]
        logning(f"  {side}: {len(cases)} cases {dict(Counter(c['expected']['behavior'] for c in cases))}")
    if args.godkend_samlet:
        logning(f"  {len(mangler)} af {len(linjer)} cases er godkendt samlet")
    elif mangler:
        logning(f"  UDKAST: {len(mangler)} af {len(linjer)} cases bygger helt eller delvist på Claudes forslag, som du ikke har bekræftet")


if __name__ == "__main__":
    main()
