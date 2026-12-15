"""Hvor dokumenterne kommer fra: mapperne i projektet ("lokal") eller OneDrive via Microsoft Graph ("azure").

Vælges i settings.py. Indlæsningerne bruger kun hent() og ved ikke, hvor filerne ligger.

Hver fils version gemmes i tabellen dokument_versioner sammen med, hvornår den blev indlæst og erstattet. Derfor kan
man altid se, hvilken version af et dokument et gammelt svar byggede på. Versionerne bruges også til at springe filer
over, der ikke er ændret i OneDrive.
"""

import hashlib
import io
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from settings import BACKEND

KILDE = BACKEND["dokumenter"]
ISO = Path(__file__).resolve().parent / "iso" / "iso_files"
SAGER = Path(__file__).resolve().parent / "help_desk" / "sager"


@dataclass
class Dokument:
    fil: str                    # sti i forhold til mappen, fx "01_Context/AIMS-01-01.md"
    indhold_id: str             # ændres kun, når indholdet ændres
    aendret: str                # hvornår filen sidst blev ændret (UTC)
    tekst: Callable[[], str]    # henter først filen, når der er brug for den
    version: Callable[[], str]


def _fra_mappe(mappe, endelse):
    for sti in sorted(mappe.rglob(f"*{endelse}")):
        data = sti.read_bytes()
        aftryk = hashlib.sha256(data).hexdigest()[:12]
        aendret = datetime.fromtimestamp(sti.stat().st_mtime, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        yield Dokument(sti.relative_to(mappe).as_posix(), aftryk, aendret,
                       lambda data=data: data.decode("utf-8-sig"), lambda aftryk=aftryk: aftryk)


def _fra_onedrive(undermappe, endelse, til_tekst, ny_endelse):
    from indlaesning.graph import Graph

    graph = Graph()
    for sti, ting in sorted(graph.filer(undermappe), key=lambda f: f[0]):
        if sti.lower().endswith(endelse) and not sti.rsplit("/", 1)[-1].startswith("~$"):  # ~$ er Words låsefiler
            yield Dokument(sti[: -len(endelse)] + ny_endelse, ting["cTag"], ting["lastModifiedDateTime"],
                           lambda i=ting["id"]: til_tekst(graph.indhold(i)), lambda i=ting["id"]: graph.version(i))


def hent(slags):
    """Alle dokumenter af slagsen "iso" eller "help_desk"."""
    if slags == "iso":
        if KILDE == "lokal":
            return list(_fra_mappe(ISO, ".md"))
        # OneDrive har Word-filerne. De gøres til markdown her med samme kode som konverter_docx.py. Navnet slutter
        # stadig på .md, så kilderne i svar og log hedder det samme i begge opsætninger
        from indlaesning.iso.konverter_docx import docx_til_md
        return list(_fra_onedrive("iso/iso_files", ".docx", lambda data: docx_til_md(io.BytesIO(data)), ".md"))
    if KILDE == "lokal":
        return list(_fra_mappe(SAGER, ".csv"))
    return list(_fra_onedrive("help_desk/sager", ".csv", lambda data: data.decode("utf-8-sig"), ".csv"))


def aendringer(con, tabel, dokumenter):
    """(nye eller ændrede dokumenter, navne på filer, der er væk) i forhold til det, der er indlæst nu."""
    nu = {fil: (kilde, indhold_id) for fil, kilde, indhold_id in con.execute(
        "select fil, kilde, indhold_id from dokument_versioner where tabel = ? and erstattet is null", (tabel,))}
    vaek = sorted(nu.keys() - {d.fil for d in dokumenter})
    return [d for d in dokumenter if nu.get(d.fil) != (KILDE, d.indhold_id)], vaek


def gem_versioner(con, tabel, dokumenter, versioner, vaek=()):
    """Kaldes i samme transaktion som rækkerne, så version og indhold altid passer sammen."""
    for fil in [*vaek, *(d.fil for d in dokumenter)]:
        con.execute("update dokument_versioner set erstattet = nu() where tabel = ? and fil = ? and erstattet is null", (tabel, fil))
    con.executemany(
        "insert into dokument_versioner (tabel, fil, kilde, version, indhold_id, aendret, indlaest) values (?, ?, ?, ?, ?, ?, nu())",
        [(tabel, d.fil, KILDE, v, d.indhold_id, d.aendret) for d, v in zip(dokumenter, versioner, strict=True)])
