# Udviklernoter

Til den, der udvikler videre (menneske eller AI-assistent): hvor projektet står, hvorfor det ser ud, som det gør, og hvad der mangler. Hvordan det køres, står i [README.md](README.md).

Sidst opdateret: 17-12-2026.

Projektet begyndte på arbejdet og blev i december 2026 flyttet til Docker og OpenRouter. Beskrivelsen af den gamle opsætning ligger i git-historikken (før commit "Skift fra Postgres til SQLite").

## Status

Målet er at lære, hvordan professionelle laver evals af et RAG-system, trin for trin efter håndbogen i `docs/`.

| Trin | Status |
|---|---|
| Chat, log, MCP-server, hybrid search og reranker | ✅ |
| 3. Golden dataset | ✅ `helpdesk-v0.1`: 60 spørgsmål, 232 kernesager og 56 nære varianter. Facit er foreslået af Claude og godkendt samlet af projektejeren 14-12-2026, ikke sag for sag (`approved: samlet`) |
| 4. Eval af søgningen alene | ✅ Kørt på `helpdesk-v0.1` |
| 5. Dommer (LLM) til svarene | ✅ `evals/koer_svar.py` med gemma 4. Alle seks målinger (16-12-2026): `evals/scorere.py` |
| 6. Kalibrering af dommeren | ❌ |
| 7. Eksperimenter | ❌ |

**Næste skridt:**
1. Azure-versionen, ét trin ad gangen: Key Vault ✅ (14-12-2026), Microsoft Graph ✅ (15-12-2026, help desk fra OneDrive, samme Recall@5), Azure AI Search ✅ (15-12-2026, Free, samme vektorer, vektorsøgning helt ens) og Application Insights ✅ (15-12-2026, OpenTelemetry, ét trace pr. spørgsmål på tværs af backend og MCP). Trin 5 ✅: hele systemet med lokal og Azure-søgning, to kørsler hver (26–29), faithfulness 0,75 i begge, forskel mindre end støjen.
2. Online evals med beskedkø (16-12-2026):
   - Trin 1 ✅ RabbitMQ, eventet svar.givet, worker med idempotens, retries med backoff, dead-letter-kø og redrive. Fundet undervejs: RabbitMQ 4 tæller ikke x-delivery-count op ved nack med requeue, så forsøg tælles med x-acquired-count.
   - Trin 2 ✅ Status (i kø / bedømmes / færdig / fejlet / ikke sendt) i Log og på trace-siden, og siden Beskedkø med køtal, redrive-knap og forklaring af teknikken. Testet: live status, dead-letter via tvungen fejl, redrive fra knappen, "ikke sendt" med RabbitMQ stoppet.
   - Trin 3 ✅ Azure Service Bus Basic i `faelles/koe/servicebus.py`, oprettet med CLI og beskrevet i Bicep. Testet mod Azure: svar bedømt i forsøg 1, samme event to gange gav dubletter = 2 og ingen ny pris, tvungen fejl gav forsøg 1-5 og dead-letter, redrive fra knappen gav bedømmelse i forsøg 1. Fundet: `delivery_count` er 0 ved første levering i Python-SDK'en, `disableLocalAuth` virker på Basic, og Service Bus tæller en låst besked med i "ventende", til den er kvitteret. Køen nede er kun testet med RabbitMQ (samme kode i backenden).
   - Trin 4 ✅ Teorien står på siden Beskedkø og i den lokale studieguide (afsnittet om beskedkøen; filen er ikke i git).
3. Eval-planen efter samtalen (16-12-2026). A–C er bygget. Facit til C er gennemgået af Fable 5.2, men 14 cases mangler stadig et menneskes blik (se nedenfor):
   - A ✅ Context Relevance (dommer), Precision@5 (kode mod facit) og Answer Relevance (dommer, 1-5) på kørsel 26–29 uden nye spørgsmål (`evals/efterbedoem.py`). Context Relevance 0,50–0,56, Precision@5 0,55–0,60, korrelation 0,61 mellem dem. Answer Relevance 1,00 i alle 108 svar: dommeren kan godt give 1 (testet med svar om noget andet), så den ligger reelt i loftet.
   - B (udkast) Claude har skrevet 171 nøglefakta til de 56 svar-spørgsmål (`evals/claude/noeglefakta-udkast.jsonl`) og 17 nye spørgsmål: 10 skal sige fra, 7 skal spørge ind (`evals/claude/nye-nej-spoergsmaal.jsonl`). Nej-spørgsmålene er tjekket mod søgningen, og 3 med en delvis løsning i videnbasen er smidt ud. Alt ligger som forslag på Gennemgang (tabellen `noeglefakta`, kandidaterne kand-061 til kand-077) og venter på godkendelse. `helpdesk-udkast3` er datasættet med udkastet: 77 cases, dev 27 svar + 7 sig fra + 5 spørg ind.
   - C (på udkast) Answer Correctness 0,93–0,97 på kørsel 26–29. Refusal Accuracy 1,00 på svar-spørgsmålene og 0,75 (9 af 12) på dev-sættets nej-spørgsmål (kørsel 30). Fejlene: "Hvad er hovedstaden i Australien?" blev besvaret med almen viden, og to vage spørgsmål fik gæt i stedet for et spørgsmål tilbage. Siderne viser "facit: udkast" ved tallene.
   - Facit gennemgået af Fable 5.2 (16-12-2026), en anden og stærkere model end den, der skrev udkastet. Den gik det igennem mod kildesagerne i en separat session (`evals/claude/fable-gennemgang.jsonl`) og godkendte 108 nøglefakta, rettede 38 og afviste 25. Alle 17 nye spørgsmål blev godkendt. De typiske fejl i udkastet var for sikre diagnoser, resultater talt som fakta og interne IT-detaljer stillet som krav. `evals/importer_fable.py` lagde dommen ind med `kandidater.facit_af = 'fable-5.2'`, og `helpdesk-v0.2` er bygget af det. Siderne viser "facit: Fable 5.2" ved tallet.
   - Med v0.2: Answer Correctness 0,95–0,99 på kørsel 26–29. Den ligger nær loftet, fordi de alt for specifikke fakta er væk. Kørsel 28 gav 0,99 første gang og 0,95 anden gang med samme facit, så dommeren svinger også ved temperatur 0. Refusal Accuracy er uændret: 1,00 og 0,75.
   - 14 cases bør et menneske stadig se på, fordi sagerne er uenige eller tynde: kand-001, 005, 008, 011, 016, 025, 028, 031, 034, 038, 040, 042, 046 og 050.
   - Gjort med Fable-facit (16-12-2026): `evals.datasaet --version v0.2 --godkend-samlet` og `evals.efterbedoem 26 27 28 29 30 --scorere answer_correctness refusal_accuracy --facit helpdesk-v0.2 --forfra`. Nej-spørgsmålene er ikke stillet igen: kørsel 30 brugte allerede de samme 17 nye spørgsmål. Retter et menneske i de 14 cases, laves en ny version, og de samme to kommandoer køres igen.
   - D: kalibrering af dommeren (du bedømmer ca. 100 påstande blindt, Cohen's kappa). E: testsættet én gang til sidst.
4. Samme agent i fire frameworks ✅ (16-12-2026): egen løkke, Pydantic AI, Claude Agent SDK og Microsoft Agent Framework i `agent_varianter/`, med samme model (Claude Haiku 5.5), prompt, værktøjer, grænser og dommer. Målt på 20 dev-spørgsmål fra `helpdesk-v0.2` (kørsel 35–38, prøvekørsler 31–34). Valget i chatten: `"orkestrering"` i settings.py. Læringsside: `docs/agent_frameworks.html`.

## Resultater indtil nu

Recall@5 på udviklingssættet (27 spørgsmål, `helpdesk-v0.1`; samme facit som det tidligere udkast):

| Søgning | 706 sager, Postgres | 680 sager, Postgres | 680 sager, SQLite |
|---|---|---|---|
| vektor | 0,82 | 0,82 | 0,82 |
| hybrid | 0,83 | 0,83 | 0,85 |
| vektor + reranker | 0,86 | 0,86 | 0,86 |
| hybrid + reranker | 0,83 | 0,83 | 0,83 |

Svarene før eksperimentet nedenfor, lokal opsætning med hybrid + reranker (14-12-2026, samme 27 spørgsmål):

| Måling | Resultat | 95 %-interval |
|---|---|---|
| Faithfulness (ikke-kalibreret dommer) | 0,56 | 0,48-0,63 |
| Korrekte kildehenvisninger | 0,79 | 0,69-0,89 |
| Svartid, median | 7,5 sek. | |
| Pris pr. svar | $0,0015 | |

**Eksperiment: højere faithfulness** (14-12-2026). Én ændring ad gangen, samme 27 dev-spørgsmål. Udgangspunktet er kørt to gange for at se, hvor meget tallene svinger af sig selv.

| Ændring | Faithfulness | Korrekte kilder | Støttede / ikke støttede påstande pr. svar |
|---|---|---|---|
| Udgangspunkt (to kørsler) | 0,56 og 0,58 | 0,79 og 0,81 | 4,5 / 3,3 (anden kørsel) |
| Temperatur 0 | 0,61 (p=0,36) | 0,81 | 4,5 / 2,9 |
| **Strengere prompt (valgt)** | **0,73** (p=0,002) | **0,90** (p=0,005) | 4,1 / 1,5 |
| Kilde på hver påstand | 0,69 (p=0,002) | 0,74 (p=0,26) | 5,2 / 2,3 |
| Strengere prompt + temperatur 0 | 0,68 | 0,92 | 3,6 / 1,7 |
| Strengere prompt + kilde på hver påstand | 0,78 (p=0,21 mod strengere prompt alene) | 0,87 | 3,6 / 1,0 |

**Samme agent i fire frameworks** (16-12-2026, kørsel 35–38). 20 dev-spørgsmål fra `helpdesk-v0.2`, én kørsel pr. variant, Claude Haiku 5.5, hybrid + reranker.

| | Egen løkke | Pydantic AI | Claude Agent SDK | MS Agent Framework |
|---|---|---|---|---|
| Faithfulness | 0,87 | 0,87 | 0,83 | 0,80 |
| Context Relevance | 0,59 | 0,58 | 0,58 | 0,54 |
| Precision@5 | 0,63 | 0,62 | 0,62 | 0,64 |
| Answer Relevance | 1,00 | 1,00 | 1,00 | 1,00 |
| Answer Correctness | 0,95 | 1,00 | 1,00 | 0,93 |
| Korrekte kilder | 0,91 | 0,88 | 0,88 | 0,85 |
| Værktøjskald pr. svar | 1,0 | 1,1 | 1,1 | 1,0 |
| Tokens ind / ud pr. svar | 3652 / 586 | 4194 / 614 | 5433 / 549 | 3690 / 564 |
| Pris pr. svar | $0,00066 | $0,00073 | $0,00082 | $0,00065 |
| Svartid, median | 5,6 s | 5,8 s | 5,4 s | 5,5 s |

Parvis mod egen løkke (samme spørgsmål) indeholder alle 95 %-intervaller for forskellen 0 på faithfulness, context relevance og korrekte kilder. Den største er Microsoft på faithfulness: −0,07 (−0,20 til +0,06, p=0,35). Ingen påviselig forskel i kvalitet. Den klare forskel er tokens: Agent SDK sender cirka 50 % mere ind, Pydantic AI cirka 15 % (svaret kommer som værktøjet `final_result`). Pris er tokens × Haikus listepris ($0,10 / $0,50 pr. million) for alle, uden caching-rabat. Hele kørslen kostede ca. $0,10, dommeren medregnet.

Prompten er skrevet ud fra fejl i dev-sættet, så gevinsten kan være mindre på nye spørgsmål. Testsættet er ikke brugt endnu. Prompten for ISO er ikke ændret, for den har ingen testspørgsmål.

Ingen af forskellene mellem søgemetoderne er statistisk sikre. Kørslerne med Postgres gik tabt, da Docker blev tømt 12-12-2026. Tallene her er skrevet af fra dengang.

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
- **Facit er bygget på sager, som den lokale søgning fandt, og sager, Claude selv slog op.** En ny søgemotor kan finde relevante sager, ingen har vurderet. De tæller som forkerte, så nye træf skal vurderes, før to motorer sammenlignes.
- **Claude foreslår facit, og et menneske godkender.** Forslag og egne mærker ligger i hver sin kolonne, så enigheden kan måles.
- **Grader:** 2 = kernesag, 1 = nær variant, 0 = nej. Kun kernesager tæller i scorerne.
- **dev/test ligger fast** i `kandidater.split`. Spørgsmål, der ligner hinanden eller deler kernesager, er på samme side. Testsættet røres først, når en løsning er valgt.

**Azure**
- **Ingen automatisk tilbagefald til `.env`**, når Key Vault er valgt. Ellers ville en fejl i adgangen aldrig blive opdaget.
- **Browser-login i stedet for login med kode:** Azures "security defaults" blokerer device code. De er ikke slået fra; `azure-login.cmd` bruger det almindelige browser-login.
- **Azure CLI ligger i containeren**, fordi `DefaultAzureCredential` skal finde et login der. I Azure ville samme kode bruge en managed identity.

**Agent-frameworks**
- **Alt, der kan være ens, står i `agent_varianter/faelles.py`**, så en forskel i tallene skyldes frameworket. Det, der ikke kunne gøres ens, står i `docs/agent_frameworks.html`: Haiku 5.5 har ingen temperatur, Agent SDK har ingen max tokens, og grænsen for værktøjskald tælles forskelligt (runder, kald eller modelsvar).
- **Fortløbende kildenumre i alle varianter** (`Kildenumre` i faelles.py). Uden den starter hver søgning ved [1] i alle tre frameworks, og så kan [1] i svaret betyde to sager. Lagt ind via `process_tool_call` (Pydantic AI), PostToolUse-hook (Agent SDK) og function middleware (Microsoft).
- **Agent SDK lukkes ned i lag:** `tools=[]` (ingen indbyggede værktøjer), `setting_sources=[]`, `strict_mcp_config`, `permission_mode="dontAsk"` og en PreToolUse-hook, der afviser og logger. `allowed_tools` alene godkender kun, den forbyder ikke.
- **Anthropic-nøglen ligger i `.env`**, ikke i Key Vault (valgt af projektejeren 16-12-2026).
- **Varianten bruges kun fra chatten**, ikke i eval-kørsler gennem `evals.koer_svar`, så en kørsels konfiguration (model, søgning) altid passer med det, der svarede.

## Pas på

- **Kør ikke `evals.kandidater --forfra`** uden grund. Udvalget afhænger af filteret, så næsten alle 60 spørgsmål ville blive skiftet ud.
- **Databasen er med i git.** Alt, der skrives i chatten, kommer med ved næste commit.
- **Rigtige sager skal anonymiseres**, før de lægges i `sager/`. Indlæsningen fjerner hilsner, men ikke navne inde i teksten.
- **Ingen login på siden.** Alle, der kan nå port 7864 og 7865, kan bruge den.
- **`mcp` er version 2:** `from mcp.server.mcpserver import MCPServer`, ikke `FastMCP`.
- **Mapper må ikke hedde det samme som en pakke** (`mcp`, `openai`) og må ikke have bindestreg.
- **Microsoft Agent Framework:** MCP-delen kræver `tenacity` uden at installere den, og uden `tool_result_content="content_only"` får modellen JSON med escapede danske bogstaver. `agent-framework-anthropic` er en beta.
- **Brug ikke `uv add --prerelease allow`.** Låsen virker så ikke med `uv sync --locked` i Docker-buildet. Kør `uv lock` uden flaget.
- **Nye pakker** tilføjes i `pyproject.toml`, og derefter køres `uv lock`. Står der en adresse til en intern pakkekilde i `UV_INDEX_URL` på computeren, skal den fjernes først, så den ikke havner i `uv.lock`.
