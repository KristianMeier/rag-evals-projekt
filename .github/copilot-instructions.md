# Instruktioner til AI-assistenter

RAG-system (ISO 42001-dokumenter og help desk-sager) med MCP-server, chat og evals. Kører i Docker.

- [README.md](../README.md): hvordan det køres og er bygget.
- [UDVIKLERNOTER.md](../UDVIKLERNOTER.md): status, beslutninger og faldgruber. Læs den, før du ændrer noget.

## Arbejdsform (brugerens præferencer)

- **Svar på dansk.**
- **Giv brugerens forslag, ændringer og tiltag en score fra 1 til 5** med en kort begrundelse.
- Korte svar, når brugeren beder om det ("svar kort").
- **Opdatér dokumentationen ved ændringer.** Fremgangsmåder skrives i README.md. Status og begrundelser skrives i UDVIKLERNOTER.md. Det samme skal ikke stå begge steder.
- **Hemmeligheder står kun i `.env`.** Vis dem aldrig i chatten, og læg dem aldrig i git.
- Spørg, før du bruger betalte tjenester i større omfang eller ændrer arkitekturen.
- `data/rag.db` indeholder brugerens egne mærker. Slet eller overskriv dem aldrig.
