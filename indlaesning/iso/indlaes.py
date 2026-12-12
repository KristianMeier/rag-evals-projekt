"""Indlæser markdown-filer fra indlaesning/iso/iso_files i databasen med bge-m3 (via OpenRouter).

Start fra projektmappen:  docker compose run --rm app python -m indlaesning.iso.indlaes
"""

import re
import sys
import time
import traceback
from pathlib import Path

from faelles import llm, soegning
from faelles.db import forbind
from faelles.logning import log_indlaesning, logning

MAPPE = Path(__file__).resolve().parent / "iso_files"  # markdown-filerne ligger ved siden af dette script
MAX_TEGN = 1500  # bge-m3 kan læse 8192 tokens, så chunks må gerne være større
OVERLAP = 200
BATCH = 16
TABEL = "iso_procedure"


def split_paa_overskrifter(tekst: str):
    """Deler markdown i sektioner og husker overskriftsstien (fx 'Indkøb > Godkendelse')."""
    sektioner, sti, linjer = [], [], []

    def gem():
        indhold = "\n".join(linjer).strip()
        if indhold:
            sektioner.append((" > ".join(sti), indhold))

    for linje in tekst.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", linje)
        if m:
            gem()
            linjer = []
            niveau = len(m.group(1))
            sti = sti[: niveau - 1] + [m.group(2).strip()]
        else:
            linjer.append(linje)
    gem()
    return sektioner


def split_lang_tekst(tekst: str):
    """Deler en lang sektion på afsnit, så chunks holder sig under MAX_TEGN."""
    if len(tekst) <= MAX_TEGN:
        return [tekst]
    chunks, aktuel = [], ""
    for afsnit in re.split(r"\n\s*\n", tekst):
        if aktuel and len(aktuel) + len(afsnit) > MAX_TEGN:
            chunks.append(aktuel.strip())
            aktuel = aktuel[-OVERLAP:] + "\n\n"  # overlap fra forrige chunk
        aktuel += afsnit + "\n\n"
        # Et enkelt afsnit der er længere end MAX_TEGN skæres hårdt
        while len(aktuel) > MAX_TEGN:
            chunks.append(aktuel[:MAX_TEGN].strip())
            aktuel = aktuel[MAX_TEGN - OVERLAP :]
    if aktuel.strip():
        chunks.append(aktuel.strip())
    return chunks


def main():
    start_tid = time.time()
    logning(f"Indlæsning startet. Mappe: {MAPPE}, model: {llm.EMBED_MODEL}, tabel: {TABEL}")
    llm.tjek_model()
    logning(f"Dimension {len(llm.embed(['test'])[0])}")

    rækker = []  # (filnavn, overskrift, chunk_nr, content, tekst_til_embedding)
    filer = sorted(MAPPE.rglob("*.md"))
    if not filer:
        logning(f"ADVARSEL: Ingen markdown-filer fundet i {MAPPE}. Tabellen røres ikke.")
        return
    for fil in filer:
        tekst = fil.read_text(encoding="utf-8").replace("\x00", "")
        nr = 0
        for overskrift, sektion in split_paa_overskrifter(tekst):
            for chunk in split_lang_tekst(sektion):
                # Filnavn og overskrift med i det, der embeddes, giver bedre søgetræf
                kontekst = f"{fil.stem} | {overskrift}\n\n{chunk}" if overskrift else f"{fil.stem}\n\n{chunk}"
                rækker.append((str(fil.relative_to(MAPPE)), overskrift, nr, chunk, kontekst))
                nr += 1
        logning(f"  {fil.relative_to(MAPPE)}: {nr} chunks")

    logning(f"{len(filer)} filer, {len(rækker)} chunks i alt.")

    # Alle vektorer hentes først, så databasen kun er låst et øjeblik, og der kan søges imens
    vektorer = []
    for i in range(0, len(rækker), BATCH):
        batch = rækker[i : i + BATCH]
        vektorer += llm.embed([r[4] for r in batch])
        print(f"  {min(i + BATCH, len(rækker))}/{len(rækker)}")  # kun i konsollen
    con = forbind()
    try:
        with con:  # én transaktion: går noget galt, bevares de gamle data
            soegning.gem_raekker(con, TABEL, ("filnavn", "chunk_nr", "overskrift", "content"),
                                 zip([(filnavn, nr, overskrift, chunk) for filnavn, overskrift, nr, chunk, _ in rækker], vektorer, strict=True))
    finally:
        con.close()
    logning(f"Indlæsning færdig: {len(rækker)} chunks indsat på {time.time() - start_tid:.0f} sekunder.")
    log_indlaesning(TABEL, len(rækker), llm.EMBED_MODEL, round((time.time() - start_tid) * 1000))


if __name__ == "__main__":
    try:
        main()
    except Exception as fejl:
        logning(f"FEJL: {fejl!r}\n{traceback.format_exc()}")
        log_indlaesning(TABEL, None, llm.EMBED_MODEL, None, fejl=f"{fejl!r}\n{traceback.format_exc()}")
        sys.exit(1)
