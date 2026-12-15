"""Kopierer tabellerne fra SQLite til Azure AI Search: samme rækker, samme tekst og samme bge-m3-vektorer.

Start fra projektmappen:  docker compose run --rm app python -m indlaesning.azure_search

Der laves ingen nye vektorer (det koster intet hos OpenRouter), og indekset oprettes forfra hver gang, så det altid
passer med SQLite. Kør den efter hver indlæsning, så længe settings.py har "soegning": "azure".
"""

import sys
import time

import numpy as np

from faelles import azure_search
from faelles.db import forbind
from faelles.logning import log_indlaesning, logning


def kopier(tabel):
    start = time.time()
    felter = list(azure_search.INDEKS[tabel]["felter"])
    con = forbind()
    try:
        raekker = con.execute(f"select id, {', '.join(felter)}, embedding from {tabel} order by id").fetchall()
    finally:
        con.close()
    if not raekker:
        logning(f"ADVARSEL: {tabel} er tom i SQLite. Indekset røres ikke.")
        return
    dokumenter = [
        {"id": str(r[0]), **dict(zip(felter, r[1:-1], strict=True)),
         "embedding": np.frombuffer(r[-1], dtype=np.float32).tolist()}
        for r in raekker
    ]
    azure_search.opret_indeks(tabel)
    azure_search.upload(tabel, dokumenter)
    # Azure gør dokumenterne søgbare lidt efter; vent, til tallet passer
    for _ in range(30):
        if azure_search.antal(tabel) == len(dokumenter):
            break
        time.sleep(2)
    i_alt = azure_search.antal(tabel)
    if i_alt != len(dokumenter):
        raise RuntimeError(f"{azure_search.INDEKS[tabel]['navn']} har {i_alt} dokumenter, men SQLite har {len(dokumenter)}")
    logning(f"{tabel} -> {azure_search.INDEKS[tabel]['navn']}: {i_alt} dokumenter på {time.time() - start:.0f} sek.")
    log_indlaesning(f"azure:{tabel}", i_alt, "baai/bge-m3 (kopieret fra SQLite)", round((time.time() - start) * 1000))


if __name__ == "__main__":
    for tabel in sys.argv[1:] or ["helpdesk_sager", "iso_procedure"]:
        kopier(tabel)
