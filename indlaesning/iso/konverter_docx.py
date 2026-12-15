"""Konverterer Word-filer (.docx) i indlaesning/iso/iso_files til markdown-filer ved siden af dem.

Start: se README ("Data"). Word-filerne er ikke i imaget, så mappen skal deles med containeren
Se markdown-filerne igennem, og kør derefter indlæsningen (indlaesning.iso.indlaes), som kun læser .md.
"""

import re
import sys
from pathlib import Path

from docx import Document
from docx.table import Table

from faelles.logning import logning

ISO_MAPPE = Path(__file__).resolve().parent
KILDE = MAAL = ISO_MAPPE / "iso_files"


def overskrift_niveau(stilnavn: str):
    """'Heading 2' eller 'Overskrift 2' giver 2, 'Title' giver 1. Andre typografier giver None."""
    if stilnavn in ("Title", "Titel"):
        return 1
    m = re.match(r"^(Heading|Overskrift)\s+(\d)$", stilnavn)
    return min(int(m.group(2)), 6) if m else None


def afsnit_til_md(afsnit) -> str:
    tekst = afsnit.text.strip()
    if not tekst:
        return ""
    stilnavn = afsnit.style.name if afsnit.style is not None else ""
    niveau = overskrift_niveau(stilnavn)
    if niveau:
        return "#" * niveau + " " + tekst
    if "List Number" in stilnavn or "Opstilling - talformat" in stilnavn:
        return "1. " + tekst
    if "List" in stilnavn or "Opstilling" in stilnavn:
        return "- " + tekst
    return tekst


def tabel_til_md(tabel: Table) -> str:
    raekker = []
    for raekke in tabel.rows:
        celler, forrige = [], None
        for c in raekke.cells:
            # En flettet celle optræder én gang pr. kolonne; teksten skrives kun i den første
            celler.append("" if c._tc is forrige else c.text.strip().replace("\n", " ").replace("|", "\\|"))
            forrige = c._tc
        raekker.append("| " + " | ".join(celler) + " |")
    if not raekker:
        return ""
    antal = len(tabel.rows[0].cells)
    raekker.insert(1, "|" + "---|" * antal)
    return "\n".join(raekker)


def docx_til_md(kilde) -> str:
    """kilde: en sti eller en åben fil (fx hentet fra OneDrive)."""
    dele = []
    for blok in Document(str(kilde) if isinstance(kilde, Path) else kilde).iter_inner_content():
        md = tabel_til_md(blok) if isinstance(blok, Table) else afsnit_til_md(blok)
        if md:
            dele.append(md)
    return "\n\n".join(dele) + "\n"


def main():
    filer = sorted(p for p in KILDE.rglob("*.docx") if not p.name.startswith("~$"))  # ~$ er Words låsefiler
    if not filer:
        logning(f"ADVARSEL: Ingen docx-filer fundet i {KILDE}")
        sys.exit(1)

    # Gamle markdown-filer, der ikke kommer fra en docx, ville blive indlæst sammen med de nye
    forventet = {p.relative_to(KILDE).with_suffix(".md") for p in filer}
    fremmede = [p for p in MAAL.rglob("*.md") if p.relative_to(MAAL) not in forventet]
    if fremmede:
        logning(
            f"STOP: {len(fremmede)} markdown-filer i {MAAL} kommer ikke fra en docx "
            f"(f.eks. {fremmede[0].name}). Flyt dem til {ISO_MAPPE / 'arkiv'} først."
        )
        sys.exit(1)

    for sti in filer:
        ud = MAAL / sti.relative_to(KILDE).with_suffix(".md")
        ud.parent.mkdir(parents=True, exist_ok=True)
        ud.write_text(docx_til_md(sti), encoding="utf-8")
    logning(f"Konverteret {len(filer)} docx-filer til markdown i {MAAL}")


if __name__ == "__main__":
    main()
