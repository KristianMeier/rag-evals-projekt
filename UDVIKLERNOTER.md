# Udviklernoter

Til den, der udvikler videre (menneske eller AI-assistent): hvor projektet står, hvorfor det ser ud, som det gør, og hvad der mangler. Hvordan det køres, står i [README.md](README.md).

Sidst opdateret: 12-12-2026.

Projektet begyndte på arbejdet og blev i december 2026 flyttet til Docker og OpenRouter. Beskrivelsen af den gamle opsætning ligger i git-historikken (før commit "Skift fra Postgres til SQLite").

## Status

Målet er at lære, hvordan professionelle laver evals af et RAG-system, trin for trin efter håndbogen i `docs/`.

| Trin | Status |
|---|---|
| Chat, log, MCP-server, hybrid search og reranker | ✅ |
| 3. Golden dataset | ⏳ 60 spørgsmål. Claude har foreslået facit (232 kernesager, 56 nære varianter). Mangler gennemgang på siden Gennemgang |
| 4. Eval af søgningen alene | ✅ Kører på udkastet. Skal køres igen, når facit er godkendt |
| 5. Dommer (LLM) til svarene | ❌ Planlagt: gemma 4 |
| 6. Kalibrering af dommeren | ❌ |
| 7. Eksperimenter | ❌ |

**Næste skridt:**
1. Gennemgå Claudes forslag, og lav `helpdesk-v0.1`.
2. Skriv flere spørgsmål, hvor systemet skal sige fra eller spørge ind. Der er kun 4, og 2 af dem er næsten ens.
3. Byg dommeren.

## Resultater indtil nu

Recall@5 på udviklingssættet (27 spørgsmål, foreløbigt facit):

| Søgning | 706 sager, Postgres | 680 sager, Postgres | 680 sager, SQLite |
|---|---|---|---|
| vektor | 0,82 | 0,82 | 0,82 |
| hybrid | 0,83 | 0,83 | 0,85 |
| vektor + reranker | 0,86 | 0,86 | 0,86 |
| hybrid + reranker | 0,83 | 0,83 | 0,83 |

Ingen af forskellene mellem metoderne er statistisk sikre. Kørslerne med Postgres gik tabt, da Docker blev tømt 12-12-2026. Tallene her er skrevet af fra dengang.

## Beslutninger og hvorfor

**Database**
- **SQLite i stedet for Postgres** (12-12-2026). Data lå i et Docker-volume og forsvandt, da Docker blev tømt. Nu er databasen en fil i projektet, som også følger med til andre computere gennem git. Prisen er, at git ikke kan flette to udgaver, så der skal arbejdes på én computer ad gangen.
- **Vektorsøgningen sammenligner med alle rækker** i numpy. Med under 2.000 rækker er det hurtigt nok og helt præcist. Vokser data til hundredtusinder, skal der et vektorindeks til (pgvector eller sqlite-vec).
- **Ordstammerne laves i Python** (`snowballstemmer`), fordi SQLite ikke kan dansk.
- **16 KB-sider i databasefilen:** filen læses gennem Dockers deling af Windows-mappen, hvor mange små læsninger er langsomme (2 sek. mod 0,3).
- **Ingen WAL-tilstand i SQLite.** Den bruger delt hukommelse, som ikke virker sikkert på en delt Windows-mappe.

**Data og søgning**
- **bge-m3** er god til dansk og står kun ét sted (`faelles/llm.py`), så indlæsning og søgning altid bruger samme model.
- **Kun problemet embeddes** for help desk-sager, fordi det ligner det, brugeren skriver. Løsningen gemmes i `content`.
- **Højst 3 sager med samme løsning**, så en driftsforstyrrelse ikke fylder alle søgeresultaterne.
- **26 sager uden rigtig løsning er fjernet** (706 → 680). Recall ændrede sig ikke, men de fylder ikke længere i top 5.
- **Kildelisten laves af backenden** ud fra søgeresultatet, så modellen ikke kan opfinde kilder.
- **MCP-serveren er modellens eneste vej til data**, så andre klienter (fx OpenWebUI) kan bruge de samme værktøjer.

**Evals**
- **Spørgsmålene kommer fra frasorterede sager**, så et spørgsmål ikke bare finder sig selv.
- **Claude foreslår facit, og et menneske godkender.** Forslag og egne mærker ligger i hver sin kolonne, så enigheden kan måles.
- **Grader:** 2 = kernesag, 1 = nær variant, 0 = nej. Kun kernesager tæller i scorerne.
- **dev/test ligger fast** i `kandidater.split`. Spørgsmål, der ligner hinanden eller deler kernesager, er på samme side. Testsættet røres først, når en løsning er valgt.

## Pas på

- **Kør ikke `evals.kandidater --forfra`** uden grund. Udvalget afhænger af filteret, så næsten alle 60 spørgsmål ville blive skiftet ud.
- **Databasen er med i git.** Alt, der skrives i chatten, kommer med ved næste commit.
- **Rigtige sager skal anonymiseres**, før de lægges i `sager/`. Indlæsningen fjerner hilsner, men ikke navne inde i teksten.
- **Ingen login på siden.** Alle, der kan nå port 7864 og 7865, kan bruge den.
- **`mcp` er version 2:** `from mcp.server.mcpserver import MCPServer`, ikke `FastMCP`.
- **Mapper må ikke hedde det samme som en pakke** (`mcp`, `openai`) og må ikke have bindestreg.
- **Nye pakker** tilføjes i `pyproject.toml`, og derefter køres `uv lock`. Står der en adresse til en intern pakkekilde i `UV_INDEX_URL` på computeren, skal den fjernes først, så den ikke havner i `uv.lock`.
