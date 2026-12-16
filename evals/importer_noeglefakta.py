"""Lægger Claudes udkast til facit v0.2 ind i databasen, så de kan godkendes på Gennemgang-siden.

    docker compose run --rm app python -m evals.importer_noeglefakta

Læser to filer i evals/claude/:
    noeglefakta-udkast.jsonl     nøglefakta pr. spørgsmål med svar, skrevet ud fra kernesagerne (grad 2)
                                 {"case_id": "helpdesk-kand-001", "noeglefakta": [{"tekst": ..., "kilder": [...]}], "note": ...}
    nye-nej-spoergsmaal.jsonl    nye spørgsmål, hvor systemet skal sige fra (refuse) eller spørge ind (clarify)
                                 {"adfaerd": "refuse", "spoergsmaal": ..., "note": ...}

Alt får status "forslag" og bliver først en del af facit, når du har godkendt det. Scriptet kan køres igen: det, der
allerede findes, røres ikke (heller ikke det, du har rettet).
"""

import json
from pathlib import Path

from faelles.db import forbind
from faelles.logning import logning

MAPPE = Path(__file__).resolve().parent / "claude"


def laes(navn):
    return [json.loads(linje) for linje in (MAPPE / navn).read_text(encoding="utf-8").splitlines() if linje.strip()]


def main():
    con = forbind()
    try:
        with con:
            fakta = 0
            for case in laes("noeglefakta-udkast.jsonl"):
                kandidat_id = case["case_id"].removeprefix("helpdesk-")
                if not con.execute("select 1 from kandidater where id = ?", (kandidat_id,)).fetchone():
                    raise SystemExit(f"Kandidaten {kandidat_id} findes ikke")
                if con.execute("select 1 from noeglefakta where kandidat_id = ?", (kandidat_id,)).fetchone():
                    continue
                for nr, f in enumerate(case["noeglefakta"], 1):
                    con.execute("insert into noeglefakta (kandidat_id, nr, tekst, claude_tekst, kilder) values (?, ?, ?, ?, ?)",
                                (kandidat_id, nr, f["tekst"], f["tekst"], json.dumps(f.get("kilder", []))))
                    fakta += 1
                if case.get("note"):
                    con.execute("update kandidater set claude_note = coalesce(claude_note || char(10), '') || ? "
                                "where id = ?", (f"Nøglefakta: {case['note']}", kandidat_id))

            nye = 0
            eksisterende = {r[0] for r in con.execute("select spoergsmaal from kandidater")}
            hoejeste = max(int(r[0].split("-")[1]) for r in con.execute("select id from kandidater"))
            for s in laes("nye-nej-spoergsmaal.jsonl"):
                if s["spoergsmaal"] in eksisterende:
                    continue
                hoejeste += 1
                con.execute(
                    "insert into kandidater (id, kilde_sagsid, kategori, emne, frasorteret_aarsag, spoergsmaal, "
                    "claude_behavior, claude_note, claude_importeret) values (?, 'ny', ?, ?, ?, ?, ?, ?, nu())",
                    (f"kand-{hoejeste:03d}", "Uden for videnbasen" if s["adfaerd"] == "refuse" else "Uklart spørgsmål",
                     s["spoergsmaal"][:60], "Nyt spørgsmål skrevet af Claude (ingen sag bag)", s["spoergsmaal"],
                     s["adfaerd"], s.get("note")))
                nye += 1
    finally:
        con.close()
    logning(f"{fakta} nøglefakta og {nye} nye spørgsmål lagt ind som forslag. Godkend dem på http://localhost:7864/gennemgang")


if __name__ == "__main__":
    main()
