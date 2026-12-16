"""Lægger Fable 5.2's gennemgang af Claudes udkast til facit ind i databasen.

    docker compose run --rm app python -m evals.importer_fable

Claude Opus skrev udkastet (nøglefakta og 17 nye nej- og spørg-ind-spørgsmål, se importer_noeglefakta.py). En anden og
stærkere model, Fable 5.2, gennemgik det mod kildesagerne i en separat session og skrev sin dom i
evals/claude/fable-gennemgang.jsonl: godkend, ret (med ny tekst) eller afvis for hvert faktum, og godkend, afvis eller
skift for den forventede adfærd.

Dommen skrives kun, hvor du ikke selv har taget stilling (status 'forslag' og behavior tom). Kandidaten får
facit_af = 'fable-5.2', så datasættet og siderne kan vise, at facit er gennemgået af en model og ikke af et menneske.
Kan køres igen uden at gøre noget to gange.
"""

import json
from pathlib import Path

from faelles.db import forbind
from faelles.logning import logning

FIL = Path(__file__).resolve().parent / "claude" / "fable-gennemgang.jsonl"
MODEL = "fable-5.2"
STATUS = {"godkend": "godkendt", "ret": "godkendt", "afvis": "afvist"}


def main():
    domme = [json.loads(linje) for linje in FIL.read_text(encoding="utf-8").splitlines() if linje.strip()]
    con = forbind()
    try:
        with con:
            # Kolonnen kom til efter databasen blev oprettet. skema.sql har den til nye databaser
            if "facit_af" not in {r[1] for r in con.execute("pragma table_info(kandidater)")}:
                con.execute("alter table kandidater add column facit_af text")
            fakta = adfaerd = 0
            berort = set()
            for d in domme:
                if d["type"] == "faktum":
                    ny_tekst = d.get("ny_tekst") if d["dom"] == "ret" else None
                    fakta += con.execute(
                        "update noeglefakta set status = ?, tekst = coalesce(?, tekst), vurderet = nu() "
                        "where kandidat_id = ? and nr = ? and status = 'forslag'",
                        (STATUS[d["dom"]], ny_tekst, d["kandidat_id"], d["nr"])).rowcount
                elif d["type"] == "adfaerd" and d["dom"] in ("godkend", "skift"):
                    adfaerd += con.execute(
                        "update kandidater set behavior = coalesce(?, claude_behavior) where id = ? and behavior is null",
                        (d.get("ny_adfaerd") if d["dom"] == "skift" else None, d["kandidat_id"])).rowcount
                elif d["type"] == "nyt_faktum":
                    raise SystemExit(f"Nyt faktum til {d['kandidat_id']}: understøttes ikke endnu")
                berort.add(d["kandidat_id"])
            con.executemany("update kandidater set facit_af = ? where id = ? and facit_af is null",
                            [(MODEL, k) for k in sorted(berort)])
    finally:
        con.close()
    logning(f"{fakta} nøglefakta og {adfaerd} adfærdsvalg vurderet af {MODEL} ({len(berort)} kandidater)")


if __name__ == "__main__":
    main()
