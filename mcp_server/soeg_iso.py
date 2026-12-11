"""Søgning i ISO 42001-dokumenterne (bge-m3 + pgvector). Bruges af MCP-serveren, som er eneste vej til data."""

from faelles.llm import soeg

TABEL = "iso_procedure"
TOP_K = 5


def retrieve_chunks(query, top_k=TOP_K):
    """Henter de top_k mest relevante chunks.

    Returnerer (chunks, målinger): chunks er en liste af (filnavn, overskrift, content, afstand).
    """
    return soeg(TABEL, "filnavn, overskrift, content", query, top_k)


def formater_kontekst(chunks):
    """Nummererede chunks med kilde, klar til at give en sprogmodel. Afstanden vises ikke for modellen."""
    return "\n\n---\n\n".join(
        f"[{i}] Kilde: {filnavn}" + (f" – {overskrift}" if overskrift else "") + f"\n{content}"
        for i, (filnavn, overskrift, content, _afstand) in enumerate(chunks, start=1)
    )