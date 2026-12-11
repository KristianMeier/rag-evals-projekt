"""Søgning i help desk-sagerne. Bruges af MCP-serveren, som er eneste vej til data.

Søgemetode (vektor/hybrid) og reranker vælges pr. spørgsmål; se faelles/soegning.py.
"""

from faelles import soegning

TABEL = "helpdesk_sager"
TOP_K = 5


def retrieve_sager(query, top_k=TOP_K, metode=soegning.STANDARD_METODE, reranker=None):
    """Returnerer (kandidater, målinger). De første top_k kandidater er dem, modellen får.

    Hver kandidats "raekke" er (sagsid, kategori, emne, content, afstand).
    """
    return soegning.soeg(TABEL, query, top_k, metode=metode, reranker=reranker)


def formater_sager(sager):
    """Nummererede sager med kilde, klar til at give en sprogmodel. Afstanden vises ikke for modellen."""
    return "\n\n---\n\n".join(
        f"[{i}] Kilde: Sag {sagsid} – {kategori} > {emne}\n{content}"
        for i, (sagsid, kategori, emne, content, _afstand) in enumerate(sager, start=1)
    )
