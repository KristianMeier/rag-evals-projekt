# Copilot-instruktioner – dst_assistant

Projektet er en RAG-løsning (ISO 42001-dokumenter om AI-ledelse og help desk-sager) med MCP-server og web-chat på SRVPYTHON3.

- **README.md** beskriver, hvordan løsningen er bygget, installeres, køres og fejlfindes.
- **UDVIKLERNOTER.md** beskriver status, næste skridt, beslutninger og risici. Læs den, før du ændrer noget.

## Arbejdsform (brugerens præferencer)

- **Svar på dansk.**
- **Giv altid brugerens forslag, ændringer og tiltag en score fra 1 til 5**, med en kort begrundelse.
- Korte svar, når brugeren beder om det ("svar kort").
- **Opdatér dokumentationen ved ændringer.** Fremgangsmåder og råd skrives i README.md. Status, beslutninger og hvorfor skrives i UDVIKLERNOTER.md. Det samme skal ikke stå begge steder.
- **Hemmeligheder står kun i `dst_assistant_2\hemmeligheder.py`** uden for projektmappen. `start_session.ps1` sætter dem som miljøvariabler, og `faelles\konfiguration.py` læser dem derfra. Assistenten må aldrig læse filen eller bede brugeren om at indsætte værdierne i chatten.
- Ved levering som zip (`dst_assistant/`): alle filer, men **uden `uv.lock`**, fordi den laves på serveren mod Nexus. Sig altid, hvilke filer der er ændret, for brugeren kopierer ofte kun dem. Arbejder assistenten direkte i mappen på G:, skal intet kopieres.
- Brugeren kan kun have **ét kommandovindue** åbent. Serverne startes derfor med `uv run python start_alle.py`.
- Brugeren er administrator i OpenWebUI og har adgang til databasen som `kmia` via et SQL-værktøj.
- Assistentens maskine har ikke Python, der kan køre projektet. Kode kan kun tjekkes med Pylance (syntaks og importer) og logik genskabes i PowerShell. Sig tydeligt, hvad der ikke er kørt.

## Faldgruber

- Start altid fra projektroden med `-m` (f.eks. `uv run python -m mcp_server.server`), ellers findes `faelles` ikke.
- Mapper må ikke hedde det samme som en pakke (`mcp`, `openai`, `fastapi`) og må ikke have bindestreg.
- `mcp` er version 2: `from mcp.server.mcpserver import MCPServer`, ikke `FastMCP`.
- Embedding-modellen står kun i `faelles\llm.py` (`EMBED_MODEL`). Skiftes den, skal begge tabeller indlæses igen.
- Databasen bruger Kerberos: `PGUSER=kmi` skal være sat (det gør `start_session.ps1`), ellers fejler det med `role "KMI" does not exist`.
