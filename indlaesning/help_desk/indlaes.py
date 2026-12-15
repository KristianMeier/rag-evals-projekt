"""Indlæser help desk-sager fra CSV-filer i databasen med bge-m3.

settings.py bestemmer, om CSV-filerne kommer fra mappen sager ("lokal") eller fra OneDrive ("azure"). Fra OneDrive
springes indlæsningen over, hvis ingen fil er ændret (--alle tvinger den). Er bare én ændret, indlæses alle igen, for
dubletter og ens løsninger findes på tværs af filerne.

Ubrugelige sager sorteres fra (se reglerne nedenfor). Før der embeddes, skrives to filer til udtraek\\:
    til_embedding.csv   præcis de tekster, der embeddes (embed_tekst) og gemmes (content)
    frasorteret.csv     de sager, der er sorteret fra, og hvorfor

Start fra projektmappen:  docker compose run --rm app python -m indlaesning.help_desk.indlaes
Kun udtrækket (ingen embedding eller database):  docker compose run --rm app python -m indlaesning.help_desk.indlaes --proeve
"""

import csv
import io
import re
import sys
import time
import traceback
from pathlib import Path

from faelles import llm, soegning
from faelles.db import forbind
from faelles.logning import log_indlaesning, logning
from indlaesning import kilder

MAPPE = Path(__file__).resolve().parent
SAGER = MAPPE / "sager"  # CSV-filerne (semikolon-separeret, kolonner som nedenfor)
UDTRAEK = MAPPE / "udtraek"
TABEL = "helpdesk_sager"
BATCH = 16

# Teksterne sammenlignes efter normalisering: små bogstaver, uden tegnsætning og uden et indledende "hej".
# Så fanges "Done :)", "Done." og "Hej, det er lavet nu." også.

# En løsning er ubrugelig, hvis den matcher et af disse mønstre helt eller har færre end MIN_ORD ord
TOMME_LOESNINGER = re.compile(
    r"(det er )?(done|afsluttet|fixet|fikset|ok|løst|lukket|udført|klaret|ordnet|lavet|dublet)( nu)?"
    r"|løst (via telefon|ved fjernsupport|sammen med bruger(en)?)"
    r"|(hjulpet|hjalp) bruger(en)?|bruger(en)? løste selv|se mail|vejledning sendt"
    r"|(løst )?se kb\d+|(koblet til )?(mi \d+ \d+|phishing sag)"
    r"|det (burde|skulle) virke nu( sig til hvis ikke)?|det virker nu"
    r"|som aftalt i telefonen er det løst nu"
    r"|(lukket som )?dublet( af| se)? inc\d+"
    r"|(lukket |bruger(en)? meldte tilbage at det )?virker efter genstart"
)
MIN_ORD = 3

# Problemet blev ikke løst. Så sorteres hele sagen fra, også selvom beskedteksten er brugbar
ULOESTE = re.compile(r"ingen svar fra bruger(en)?( lukket.*)?|kunne ikke genskabe fejlen( lukket.*)?|afventer\b.*")

# Beskeder til brugeren, der ikke er en løsning
TOMME_BESKEDER = re.compile(
    r"vi har allerede din sag inc\d+ og arbejder på den vi lukker denne så du ikke får to svar"
    r"|kan du prøve at genstarte og skrive hvis det fortsætter"
)
# Kun et opklarende spørgsmål: "Sker det på alle filer, eller kun på én bestemt?"
KUN_SPOERGSMAAL = re.compile(r"[^.!?]*\?( Så ringer jeg dig op\.)?")
# Indledning og afslutning, der ikke siger noget om løsningen. Fjernes kun, når beskeden vurderes
STANDARDTEKST = re.compile(
    r"^(Kære|Hi|Hej)\s+\S+[,!]?\s+|Tak for din henvendelse\.\s*"
    r"|\s*Hvis du har spørgsmål, eller hvis problemet opstår igen.*$"
)

# Beskrivelser uden indhold. Så bruges Emne som problem
TOM_BESKRIVELSE = re.compile(r"som emnet siger|se emne")

# Højst så mange sager med præcis samme løsning, så de ikke fylder alle søgeresultaterne
MAKS_SAMME_LOESNING = 3

# Sidste afsnit er en hilsen/underskrift, hvis det starter sådan her
SIGNATUR = re.compile(r"^(mvh|vh|venlig hilsen|hilsen|god dag)\b|^tak!?\s*($|\n)|^/", re.IGNORECASE)
# Underskrift på samme linje som teksten: "Det virker nu. /Kim", "Klaret. Mvh Kim", "se emne Tak! Peter"
SIGNATUR_I_LINJE = re.compile(r"\s+/\s*\w+$|\s+(mvh|vh)\b.*$|\s+tak!.*$", re.IGNORECASE)


def rens(tekst):
    """Fjerner 'Hej <navn>' i starten og hilsen/underskrift i slutningen og samler mellemrum."""
    afsnit = [a.strip() for a in re.split(r"\n\s*\n", (tekst or "").strip()) if a.strip()]
    if afsnit:
        linjer = afsnit[0].splitlines()
        if re.match(r"hej\b", linjer[0].strip(), re.IGNORECASE) and len(linjer[0].split()) <= 3:
            afsnit[0] = "\n".join(linjer[1:]).strip()
    while afsnit and (not afsnit[-1] or SIGNATUR.match(afsnit[-1])):
        afsnit.pop()
    tekst = re.sub(r"\s+", " ", " ".join(afsnit)).strip()
    return SIGNATUR_I_LINJE.sub("", tekst).strip()


def normaliser(tekst):
    """Små bogstaver, uden tegnsætning og uden et indledende 'hej'. Kun til sammenligning."""
    ord_ = re.sub(r"[^\w\s]", " ", tekst.lower()).split()
    if ord_[:1] == ["hej"]:
        ord_ = ord_[1:]
    return " ".join(ord_)


def brugbar(tekst):
    """True, hvis en (renset) løsning faktisk siger noget."""
    n = normaliser(tekst)
    return len(n.split()) >= MIN_ORD and not TOMME_LOESNINGER.fullmatch(n) and not ULOESTE.fullmatch(n)


def brugbar_besked(besked):
    """Som brugbar(), men et opklarende spørgsmål eller "vi har allerede din sag" er heller ikke en løsning."""
    kerne = STANDARDTEKST.sub("", besked).strip()
    return brugbar(besked) and not KUN_SPOERGSMAAL.fullmatch(kerne) and not TOMME_BESKEDER.fullmatch(normaliser(kerne))


def kort(tekst):
    """Til årsagen i frasorteret.csv."""
    tekst = re.sub(r"\s+", " ", (tekst or "").strip())
    return repr(tekst[:40]) if tekst else "tom"


def sorter(sager):
    """Returnerer (beholdte, frasorterede). Beholdte er dicts med alt, der skrives og embeddes."""
    beholdte, frasorterede = [], []
    set_foer = {}  # nøgle (emne, problem, løsning) -> første SagsID
    samme_loesning = {}  # løsning -> [SagsID, ...]
    for s in sager:
        problem = rens(s["Beskrivelse"])
        loesning = rens(s["Løsning"])
        besked = rens(s["Beskedtekst"])
        ok_loesning, ok_besked = brugbar(loesning), brugbar_besked(besked)
        basis = {"SagsID": s["SagsID"], "Kategori": s["Kategori"], "Emne": s["Emne"]}

        if ULOESTE.fullmatch(normaliser(loesning)):
            frasorterede.append({**basis, "Årsag": f"Uløst sag (Løsning={kort(s['Løsning'])})"})
            continue
        if not (ok_loesning or ok_besked):
            aarsag = f"Ingen brugbar løsning (Løsning={kort(s['Løsning'])}, Beskedtekst={kort(s['Beskedtekst'])})"
            frasorterede.append({**basis, "Årsag": aarsag})
            continue
        if TOM_BESKRIVELSE.fullmatch(normaliser(problem)) or len(normaliser(problem).split()) < MIN_ORD:
            problem = s["Emne"]
        if not problem:
            frasorterede.append({**basis, "Årsag": "Tom beskrivelse og emne"})
            continue

        loesningstekst = ((loesning if ok_loesning else "") + "|" + (besked if ok_besked else "")).lower()
        noegle = (s["Emne"].lower(), problem.lower(), loesningstekst)
        if noegle in set_foer:
            frasorterede.append({**basis, "Årsag": f"Dublet af {set_foer[noegle]}"})
            continue
        set_foer[noegle] = s["SagsID"]

        tidligere = samme_loesning.setdefault(loesningstekst, [])
        if len(tidligere) >= MAKS_SAMME_LOESNING:
            aarsag = f"Samme løsning findes allerede i {MAKS_SAMME_LOESNING} sager ({', '.join(tidligere)})"
            frasorterede.append({**basis, "Årsag": aarsag})
            continue
        tidligere.append(s["SagsID"])

        content = f"Problem: {problem}"
        if ok_loesning:
            content += f"\nLøsning (IT): {loesning}"
        if ok_besked:
            content += f"\nSvar til brugeren: {besked}"
        # Kun problemet embeddes, for det ligner det, brugeren skriver
        embed_tekst = f"{s['Kategori']} > {s['Emne']}: {problem}"
        beholdte.append({**basis, "embed_tekst": embed_tekst, "content": content})
    return beholdte, frasorterede


def skriv_csv(sti, raekker, kolonner):
    """utf-8-sig og semikolon, så filen kan åbnes direkte i Excel."""
    sti.parent.mkdir(parents=True, exist_ok=True)
    with sti.open("w", encoding="utf-8-sig", newline="") as f:
        skriver = csv.DictWriter(f, fieldnames=kolonner, delimiter=";")
        skriver.writeheader()
        skriver.writerows(raekker)


def main(kun_udtraek=False, alle=False):
    start_tid = time.time()
    filer = kilder.hent("help_desk")
    if not filer:
        logning(f"ADVARSEL: Ingen CSV-filer fundet (kilde: {kilder.KILDE}). Tabellen røres ikke.")
        return
    con = forbind()
    try:
        aendrede, vaek = kilder.aendringer(con, TABEL, filer)
    finally:
        con.close()
    if kilder.KILDE == "azure" and not (aendrede or vaek or alle or kun_udtraek):
        logning(f"Ingen af de {len(filer)} filer er ændret siden sidst. Intet at gøre.")
        return
    sager = []
    for fil in filer:
        sager += list(csv.DictReader(io.StringIO(fil.tekst(), newline=""), delimiter=";"))
    versioner = [] if kun_udtraek else [fil.version() for fil in filer]
    logning(f"Help desk-indlæsning startet. {len(sager)} sager fra {len(filer)} fil(er), tabel: {TABEL}")

    beholdte, frasorterede = sorter(sager)
    skriv_csv(UDTRAEK / "til_embedding.csv", beholdte, ["SagsID", "Kategori", "Emne", "embed_tekst", "content"])
    skriv_csv(UDTRAEK / "frasorteret.csv", frasorterede, ["SagsID", "Kategori", "Emne", "Årsag"])
    logning(f"  {len(beholdte)} sager beholdt, {len(frasorterede)} sorteret fra. Se {UDTRAEK}")

    if kun_udtraek:
        logning("Prøvekørsel (--proeve): intet sendt til embedding, databasen er ikke rørt.")
        return
    if not beholdte:
        logning("ADVARSEL: Ingen brugbare sager. Tabellen røres ikke.")
        return

    llm.tjek_model()
    # Alle vektorer hentes først, så databasen kun er låst et øjeblik, og der kan søges imens
    vektorer = []
    for i in range(0, len(beholdte), BATCH):
        batch = beholdte[i : i + BATCH]
        vektorer += llm.embed([s["embed_tekst"] for s in batch])
        print(f"  {min(i + BATCH, len(beholdte))}/{len(beholdte)}")  # kun i konsollen
    con = forbind()
    try:
        with con:  # én transaktion: går noget galt, bevares de gamle data
            soegning.gem_raekker(con, TABEL, ("sagsid", "kategori", "emne", "content"),
                                 zip([(s["SagsID"], s["Kategori"], s["Emne"], s["content"]) for s in beholdte], vektorer, strict=True))
            kilder.gem_versioner(con, TABEL, filer, versioner, vaek)
    finally:
        con.close()
    logning(f"Help desk-indlæsning færdig: {len(beholdte)} sager indsat på {time.time() - start_tid:.0f} sekunder.")
    log_indlaesning(TABEL, len(beholdte), llm.EMBED_MODEL, round((time.time() - start_tid) * 1000),
                    frasorteret=len(frasorterede))
    try:  # filen til Claude Cowork skal altid passe til tabellen
        from evals.claude_filer import skriv_sager
        skriv_sager()
    except Exception as fejl:
        logning(f"ADVARSEL: Kunne ikke skrive sagerne til evals/claude: {fejl!r}")


if __name__ == "__main__":
    try:
        main(kun_udtraek="--proeve" in sys.argv, alle="--alle" in sys.argv)
    except Exception as fejl:
        logning(f"FEJL: {fejl!r}\n{traceback.format_exc()}")
        log_indlaesning(TABEL, None, llm.EMBED_MODEL, None, fejl=f"{fejl!r}\n{traceback.format_exc()}")
        sys.exit(1)
