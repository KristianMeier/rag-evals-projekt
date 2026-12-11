"""Fælles adgang til embeddings (bge-m3 via OpenRouter) og databasen (Postgres med pgvector i Docker).

Bruges af både indlæsningerne og MCP-serverens søgninger, så embedding-modellen kun står ét sted.
Skiftes modellen, skal ALLE tabeller indlæses igen (ISO og help desk).
"""

import os
import time

import psycopg2
from openai import OpenAI

from faelles.konfiguration import hemmeligheder, kraev
from faelles.logning import logning

OPENROUTER_URL = "https://openrouter.ai/api/v1"
EMBED_MODEL = "baai/bge-m3"  # navnet som det står hos OpenRouter
DIMENSION = 1024  # bge-m3 giver 1024-dimensionelle vektorer
DB_HOST = os.environ.get("PG_HOST", "localhost")  # "db" i docker compose
DB_NAVN = "rag"

kraev("OPENROUTER_API_KEY")

embed_client = OpenAI(base_url=OPENROUTER_URL, api_key=hemmeligheder.OPENROUTER_API_KEY, timeout=300)


def embed(tekster):
    """Liste af tekster -> liste af vektorer (i samme rækkefølge)."""
    svar = embed_client.embeddings.create(model=EMBED_MODEL, input=tekster)
    return [d.embedding for d in sorted(svar.data, key=lambda d: d.index)]


def tjek_model():
    """Logger en advarsel, hvis embedding-modellen ikke findes hos OpenRouter."""
    svar = embed_client.get("/embeddings/models", cast_to=object)
    modeller = {m["id"] for m in svar.get("data", [])}
    if EMBED_MODEL not in modeller:
        andre = [m for m in modeller if "bge" in m or "e5" in m or "embed" in m]
        logning(f"ADVARSEL: {EMBED_MODEL} står ikke på OpenRouters liste. Embedding-modeller: {andre}")


def forbind():
    """Forbindelse til den lokale database. Bruges af både indlæsningerne og søgningerne."""
    return psycopg2.connect(
        host=DB_HOST, dbname=DB_NAVN, user=hemmeligheder.PG_BRUGER, password=hemmeligheder.PG_KODE
    )


def soeg(tabel, kolonner, spoergsmaal, antal):
    """De 'antal' rækker i tabel, der ligner spørgsmålet mest.

    Returnerer (rækker, målinger). Hver række har kolonnerne plus cosinus-afstanden til sidst
    (0 = ens, 1 = intet til fælles). Målinger er {"ms_embed": ..., "ms_db": ...} til hændelsesloggen.
    """
    start = time.perf_counter()
    embedding = embed([spoergsmaal])[0]
    efter_embed = time.perf_counter()
    conn = forbind()
    try:
        with conn.cursor() as cur:
            # <=> = cosinus-afstand, matcher hnsw-indekset (vector_cosine_ops)
            cur.execute(
                f"select {kolonner}, embedding <=> %s::vector as afstand from {tabel} "
                "order by embedding <=> %s::vector limit %s",
                (embedding, embedding, antal),
            )
            raekker = cur.fetchall()
    finally:
        conn.close()
    maalinger = {
        "ms_embed": round((efter_embed - start) * 1000),
        "ms_db": round((time.perf_counter() - efter_embed) * 1000),
    }
    return raekker, maalinger
