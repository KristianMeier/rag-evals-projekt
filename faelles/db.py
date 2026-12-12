"""Forbindelse til databasen: SQLite-filen data/rag.db i projektmappen.

Filen ligger i projektet (ikke i Docker), så data overlever, at containere, images og volumes slettes, og så den
kan følge med i git til en anden computer. Tabellerne står i faelles/skema.sql og oprettes af sig selv.

    con = forbind()
    with con:                                  # én transaktion: gemmes til sidst, eller rulles tilbage ved fejl
        con.execute("insert ... values (?)", (x,))
    con.close()                                # "with" lukker ikke forbindelsen, så brug try/finally
"""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_FIL = Path(__file__).resolve().parent.parent / "data" / "rag.db"
SKEMA = Path(__file__).resolve().parent / "skema.sql"

_skema_klar = False


def _nu():
    """Tidspunkt i UTC, samme format som standardværdierne i skema.sql. Siden viser det i lokal tid."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def forbind():
    """Ny forbindelse. Husk at lukke den. Er en anden i gang med at skrive, ventes der op til 60 sek."""
    global _skema_klar
    DB_FIL.parent.mkdir(exist_ok=True)
    con = sqlite3.connect(DB_FIL, timeout=60)
    con.create_function("nu", 0, _nu)  # så SQL kan skrive: set faerdig = nu()
    # 16 KB pr. side: filen ligger på Windows' disk, og mange små læsninger derfra er langsomme (vektorerne tog 2 sek.
    # med standarden på 4 KB og 0,3 med 16). Virker kun, når filen oprettes
    con.execute("pragma page_size = 16384")
    con.execute("pragma foreign_keys = on")
    if not _skema_klar:
        con.executescript(SKEMA.read_text(encoding="utf-8"))
        _skema_klar = True
    return con


def til_json(vaerdi):
    """Python-værdi -> tekst til en json-kolonne. Alt, der ikke er JSON, gemmes som tekst."""
    return None if vaerdi is None else json.dumps(vaerdi, ensure_ascii=False, default=str)
