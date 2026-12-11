"""Logning.

logning():       kort oversigt til mennesker i log\\iso_procedure_log.txt (samme model som PowerShell-funktionen Logning).
log_haendelse(): detaljeret hændelseslog som JSON-linjer i log\\<komponent>\\<dato>.jsonl, så hele forløbet
                 for et spørgsmål kan findes ud fra dets id (se README, "Logning").
"""

import json
import threading
from datetime import date, datetime
from pathlib import Path

# Logfilerne ligger i mappen log\ i projektmappen
LOGMAPPE = Path(__file__).resolve().parent.parent / "log"
LOGFIL = LOGMAPPE / "iso_procedure_log.txt"

_lås = threading.Lock()  # chatten kan få flere spørgsmål på samme tid


def logning(log_besked, log_fil=LOGFIL, skriv_log=True):
    """Skriver tidspunkt + besked til logfilen og viser den også i konsollen.

    log_besked : Teksten der skal logges.
    log_fil    : Logfilen hvor log_besked skrives til.
    skriv_log  : Sæt til False for at slå logning til filen fra.
    """
    linje = f"{datetime.now():%d-%m-%Y %H:%M:%S} {log_besked}"
    print(linje)
    if skriv_log:
        log_fil = Path(log_fil)
        log_fil.parent.mkdir(parents=True, exist_ok=True)
        with _lås, log_fil.open("a", encoding="utf-8") as f:
            f.write(linje + "\n")


def log_haendelse(komponent, type_, **data):
    """Skriver én hændelse som én JSON-linje i log\\<komponent>\\<ÅÅÅÅ-MM-DD>.jsonl.

    komponent : "backend" eller "mcp". Hver proces har sin egen fil, så linjer fra flere processer ikke blandes.
    type_     : hændelsens type, fx "spoergsmaal", "model_svar", "vaerktoej", "soegning", "svar", "fejl".
    data      : resten af felterne. Alt, der ikke er JSON, gemmes som tekst.
    Fejler skrivningen, vises det kun i konsollen. Logning må aldrig stoppe et svar.
    """
    haendelse = {"tid": datetime.now().isoformat(timespec="milliseconds"), "type": type_, **data}
    fil = LOGMAPPE / komponent / f"{date.today():%Y-%m-%d}.jsonl"
    try:
        fil.parent.mkdir(parents=True, exist_ok=True)
        linje = json.dumps(haendelse, ensure_ascii=False, default=str)
        with _lås, fil.open("a", encoding="utf-8") as f:
            f.write(linje + "\n")
    except Exception as fejl:
        print(f"Kunne ikke skrive hændelseslog {fil}: {fejl!r}")
