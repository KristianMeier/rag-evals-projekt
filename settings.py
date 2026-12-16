"""Vælg for hver del, om den skal køre lokalt eller i Azure. Ret her, og kør: docker compose restart app"""

BACKEND = {
    "secrets":      "azure",   # "azure" = Azure Key Vault,          "lokal" = .env
    "dokumenter":   "azure",   # "azure" = Microsoft Graph,          "lokal" = filer i indlaesning/
    "soegning":     "azure",   # "azure" = Azure AI Search,          "lokal" = SQLite + bge-m3 + BM25 + RRF + reranker
    "monitorering": "azure",   # "azure" = Application Insights,     "lokal" = egen log i databasen
    "koe":          "azure",   # "azure" = Azure Service Bus (Basic),  "lokal" = RabbitMQ i Docker. Genstart også worker
}

# Online evals: så stor en andel af chattens svar bedømmes i baggrunden (1.0 = alle). I drift typisk 0.1-0.2
ONLINE_EVAL_ANDEL = 1.0

# Dele, hvor Azure-udgaven er bygget. Resten kommer trin for trin
AZURE_KLAR = {"secrets", "dokumenter", "soegning", "monitorering", "koe"}

for _del, _valg in BACKEND.items():
    if _valg not in ("lokal", "azure"):
        raise SystemExit(f'settings.py: {_del} er {_valg!r}. Brug "lokal" eller "azure".')
    if _valg == "azure" and _del not in AZURE_KLAR:
        raise SystemExit(f'settings.py: Azure-udgaven af {_del} er ikke bygget endnu. Brug "lokal".')
