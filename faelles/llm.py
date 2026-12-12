"""Embeddings (bge-m3 via OpenRouter).

Bruges af både indlæsningerne og søgningen (soegning.py), så embedding-modellen kun står ét sted.
Skiftes modellen, skal ALLE tabeller indlæses igen (ISO og help desk).
"""

from openai import OpenAI

from faelles.konfiguration import hemmeligheder, kraev
from faelles.logning import logning

OPENROUTER_URL = "https://openrouter.ai/api/v1"
EMBED_MODEL = "baai/bge-m3"  # navnet som det står hos OpenRouter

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
