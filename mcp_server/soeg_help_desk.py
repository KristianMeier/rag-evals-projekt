"""Søgning i help desk-sagerne (bge-m3 + pgvector). Bruges af MCP-serveren, som er eneste vej til data."""

from faelles.llm import soeg

TABEL = "helpdesk_sager"
TOP_K = 5


def retrieve_sager(query, top_k=TOP_K):
    """Henter de top_k mest lignende sager.

    Returnerer (sager, målinger): sager er en liste af (sagsid, kategori, emne, content, afstand).
    """
    return soeg(TABEL, "sagsid, kategori, emne, content", query, top_k)


def formater_sager(sager):
    """Nummererede sager med kilde, klar til at give en sprogmodel. Afstanden vises ikke for modellen."""
    return "\n\n---\n\n".join(
        f"[{i}] Kilde: Sag {sagsid} – {kategori} > {emne}\n{content}"
        for i, (sagsid, kategori, emne, content, _afstand) in enumerate(sager, start=1)
    )
