"""Indlæser ISO-dokumenterne i databasen med bge-m3 (via OpenRouter).

Start fra projektmappen:  docker compose run --rm app python -m indlaesning.iso.indlaes

settings.py bestemmer, hvor de kommer fra: markdown-filerne i iso_files ("lokal") eller Word-filerne i OneDrive ("azure").
Fra OneDrive indlæses kun nye og ændrede filer. --alle tager dem alle, fx når embedding-modellen er skiftet.
"""

import re
import sys
import time
import traceback
from pathlib import PurePosixPath

from faelles import llm, soegning
from faelles.db import forbind
from faelles.logning import log_indlaesning, logning
from indlaesning import kilder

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


def main(alle=False):
    start_tid = time.time()
    logning(f"Indlæsning startet. Kilde: {kilder.KILDE}, model: {llm.EMBED_MODEL}, tabel: {TABEL}")
    dokumenter = kilder.hent("iso")
    if not dokumenter:
        logning("ADVARSEL: Ingen ISO-dokumenter fundet. Tabellen røres ikke.")
        return
    con = forbind()
    try:
        aendrede, vaek = kilder.aendringer(con, TABEL, dokumenter)
    finally:
        con.close()
    if alle or kilder.KILDE == "lokal":
        aendrede = dokumenter
    if not aendrede and not vaek:
        logning(f"Ingen af de {len(dokumenter)} filer er ændret siden sidst. Intet at gøre.")
        return
    logning(f"{len(aendrede)} af {len(dokumenter)} filer er nye eller ændrede, {len(vaek)} er fjernet")
    llm.tjek_model()
    logning(f"Dimension {len(llm.embed(['test'])[0])}")

    rækker = []  # (filnavn, overskrift, chunk_nr, content, tekst_til_embedding)
    versioner = []
    for dokument in aendrede:
        tekst = dokument.tekst().replace("\r\n", "\n").replace("\x00", "")
        versioner.append(dokument.version())
        stamme = PurePosixPath(dokument.fil).stem
        nr = 0
        for overskrift, sektion in split_paa_overskrifter(tekst):
            for chunk in split_lang_tekst(sektion):
                # Filnavn og overskrift med i det, der embeddes, giver bedre søgetræf
                kontekst = f"{stamme} | {overskrift}\n\n{chunk}" if overskrift else f"{stamme}\n\n{chunk}"
                rækker.append((dokument.fil, overskrift, nr, chunk, kontekst))
                nr += 1
        logning(f"  {dokument.fil} (version {versioner[-1]}): {nr} chunks")

    logning(f"{len(aendrede)} filer, {len(rækker)} chunks i alt.")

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
                                 zip([(filnavn, nr, overskrift, chunk) for filnavn, overskrift, nr, chunk, _ in rækker], vektorer, strict=True),
                                 kun=None if len(aendrede) == len(dokumenter) else [d.fil for d in aendrede] + vaek)
            kilder.gem_versioner(con, TABEL, aendrede, versioner, vaek)
            i_alt = con.execute(f"select count(*) from {TABEL}").fetchone()[0]
    finally:
        con.close()
    logning(f"Indlæsning færdig: {len(rækker)} chunks indsat på {time.time() - start_tid:.0f} sekunder.")
    log_indlaesning(TABEL, i_alt, llm.EMBED_MODEL, round((time.time() - start_tid) * 1000))


if __name__ == "__main__":
    try:
        main(alle="--alle" in sys.argv)
    except Exception as fejl:
        logning(f"FEJL: {fejl!r}\n{traceback.format_exc()}")
        log_indlaesning(TABEL, None, llm.EMBED_MODEL, None, fejl=f"{fejl!r}\n{traceback.format_exc()}")
        sys.exit(1)
