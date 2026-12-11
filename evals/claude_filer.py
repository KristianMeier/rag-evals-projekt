"""Filer til Claude Cowork, som foreslår facit for kandidaterne (trin 3). Cowork læser og skriver direkte i mappen.

Skriver til evals/claude/ (mappen er delt med Windows, se docker-compose.yml):
    de-706-sager.csv               alle indekserede help desk-sager. Skrives også automatisk ved hver indlæsning
    de-60-spoergsmaal.csv          alle kandidaterne
    spoergsmaal-del-1-af-3.csv ... kandidaterne delt i bidder, så hvert svar fra Claude ikke bliver for langt

prompt.md ligger fast i mappen og skrives ikke af scriptet.

Kør:
    docker compose run --rm app python -m evals.claude_filer
"""

import csv
from pathlib import Path

from faelles.db import forbind
from faelles.logning import logning

MAPPE = Path(__file__).resolve().parent / "claude"
SAGER_FIL = MAPPE / "de-706-sager.csv"   # navnet er fast, så prompten passer, også hvis antallet ændrer sig
SPOERGSMAAL_FIL = MAPPE / "de-60-spoergsmaal.csv"
ANTAL_DELE = 3


def _skriv(sti, kolonner, raekker):
    """Almindelig CSV (komma, UTF-8 med BOM), som både Claude og Excel kan læse."""
    sti.parent.mkdir(parents=True, exist_ok=True)
    with sti.open("w", encoding="utf-8-sig", newline="") as f:
        skriver = csv.writer(f)
        skriver.writerow(kolonner)
        skriver.writerows(raekker)


def _hent(sql):
    con = forbind()
    try:
        with con, con.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()
    finally:
        con.close()


def skriv_sager():
    raekker = _hent("select sagsid, kategori, emne, content from helpdesk_sager order by sagsid")
    _skriv(SAGER_FIL, ["sagsid", "kategori", "emne", "content"], raekker)
    logning(f"  {len(raekker)} sager skrevet til {SAGER_FIL.relative_to(MAPPE.parent.parent)}")
    return len(raekker)


def skriv_spoergsmaal():
    raekker = _hent("select id, kategori, emne, spoergsmaal from kandidater order by id")
    kolonner = ["id", "kategori", "emne", "spoergsmaal"]
    _skriv(SPOERGSMAAL_FIL, kolonner, raekker)
    for gammel in MAPPE.glob("spoergsmaal-del-*.csv"):
        gammel.unlink()
    stoerrelse = -(-len(raekker) // ANTAL_DELE)  # rundet op
    for nr in range(ANTAL_DELE):
        del_ = raekker[nr * stoerrelse : (nr + 1) * stoerrelse]
        if del_:
            _skriv(MAPPE / f"spoergsmaal-del-{nr + 1}-af-{ANTAL_DELE}.csv", kolonner, del_)
    logning(f"  {len(raekker)} spørgsmål skrevet til {SPOERGSMAAL_FIL.relative_to(MAPPE.parent.parent)} "
            f"og delt i {ANTAL_DELE} bidder")
    return len(raekker)


if __name__ == "__main__":
    skriv_sager()
    skriv_spoergsmaal()
