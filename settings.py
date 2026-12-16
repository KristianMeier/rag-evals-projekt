"""Vælg for hver del, om den skal køre lokalt eller i Azure. Ret her, og kør: docker compose restart app"""

BACKEND = {
    "secrets":      "azure",   # "azure" = Azure Key Vault,          "lokal" = .env
    "dokumenter":   "azure",   # "azure" = Microsoft Graph,          "lokal" = filer i indlaesning/
    "soegning":     "azure",   # "azure" = Azure AI Search,          "lokal" = SQLite + bge-m3 + BM25 + RRF + reranker
    "monitorering": "azure",   # "azure" = Application Insights,     "lokal" = egen log i databasen
    "koe":          "azure",   # "azure" = Azure Service Bus (Basic),  "lokal" = RabbitMQ i Docker. Genstart også worker
    # Hvem kører agent-løkken i chatten, tilstanden Help desk? "egen" = min egen løkke med qwen via OpenRouter. De andre
    # er den samme agent bygget i et framework, med Claude Haiku via Anthropic og fast søgning (se agent_varianter/).
    # Kræver ANTHROPIC_API_KEY i .env. De andre tilstande og eval-kørslerne (evals.koer_svar) bruger altid "egen".
    # De fire sammenlignes med: docker compose exec app python -m agent_varianter.sammenlign
    "orkestrering": "egen",    # "egen" | "pydantic_ai" | "claude_agent_sdk" | "ms_agent_framework"
}

# Online evals: så stor en andel af chattens svar bedømmes i baggrunden (1.0 = alle). I drift typisk 0.1-0.2
ONLINE_EVAL_ANDEL = 1.0

# Dele, hvor Azure-udgaven er bygget. Resten kommer trin for trin
AZURE_KLAR = {"secrets", "dokumenter", "soegning", "monitorering", "koe"}
# Agent-varianter, der er bygget
ORKESTRERING_KLAR = {"egen", "pydantic_ai", "claude_agent_sdk", "ms_agent_framework"}

for _del, _valg in BACKEND.items():
    if _del == "orkestrering":
        if _valg not in ORKESTRERING_KLAR:
            raise SystemExit(f"settings.py: orkestrering er {_valg!r}. Bygget indtil nu: {sorted(ORKESTRERING_KLAR)}")
        continue
    if _valg not in ("lokal", "azure"):
        raise SystemExit(f'settings.py: {_del} er {_valg!r}. Brug "lokal" eller "azure".')
    if _valg == "azure" and _del not in AZURE_KLAR:
        raise SystemExit(f'settings.py: Azure-udgaven af {_del} er ikke bygget endnu. Brug "lokal".')
