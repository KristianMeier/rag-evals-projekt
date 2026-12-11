"""Søgning i ISO 42001-dokumenterne. Bruges af MCP-serveren, som er eneste vej til data.

Søgemetode (vektor/hybrid) og reranker vælges pr. spørgsmål; se faelles/soegning.py.
"""

from faelles import soegning

TABEL = "iso_procedure"
TOP_K = 5


def retrieve_chunks(query, top_k=TOP_K, metode=soegning.STANDARD_METODE, reranker=None):
    """Returnerer (kandidater, målinger). De første top_k kandidater er dem, modellen får.

    Hver kandidats "raekke" er (filnavn, overskrift, content, afstand).
    """
    return soegning.soeg(TABEL, query, top_k, metode=metode, reranker=reranker)


def formater_kontekst(chunks):
    """Nummererede chunks med kilde, klar til at give en sprogmodel. Afstanden vises ikke for modellen."""
    return "\n\n---\n\n".join(
        f"[{i}] Kilde: {filnavn}" + (f" – {overskrift}" if overskrift else "") + f"\n{content}"
        for i, (filnavn, overskrift, content, _afstand) in enumerate(chunks, start=1)
    )
