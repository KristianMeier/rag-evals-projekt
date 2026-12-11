# Udviklernoter – ISO 42001 og help desk (RAG, MCP og web-chat)

Til den, der udvikler videre (kollega eller AI-assistent). Filen beskriver, **hvor projektet står, hvorfor det ser ud, som det gør, og hvad der mangler**. Hvordan løsningen installeres, køres og fejlfindes, står i **README.md** og gentages ikke her. Brugerens arbejdsform står i `.github\copilot-instructions.md`.

Sidst opdateret: 11-12-2026.

## 1. Miljøet

| Ting | Værdi |
|---|---|
| Python-server | SRVPYTHON3, Windows, domæne `dstlm01`, bruger `KMI` |
| Projektmappe | `G:\servicedesk\Administration\Udvikling\dst_assistant` = `\\nas1\data\servicedesk\Administration\Udvikling\dst_assistant` |
| Python-miljø | uv 0.9.9, Python 3.12.13. Miljøet skal ligge lokalt: `UV_PROJECT_ENVIRONMENT=%LOCALAPPDATA%\uv-envs\dst_assistant` |
| Pakker | Kun fra Nexus: `https://srvnexus1.dst.dk/repository/dstpypiall/simple` (står i `pyproject.toml` og `UV_INDEX_URL`) |
| Netværk | Air-gapped. Egne certifikater, derfor `native-tls = true` |
| Database | `srvpostgres10.dst.local:1608`, service `udv_d0003`, pgvector. Login med **Kerberos (GSSAPI)** |
| Tabeller | `p1000044.iso_procedure` og `p1000044.helpdesk_sager`, ejet af rollen `p1000044_c` |
| Sprogmodeller | srvllm (2× H100). Embeddings: `https://srvllm.dst.local/ollama/v1` (`bge-m3:latest`). Chat: `https://srvllm.dst.local/v1` (vLLM, `llama-3.3-70b` = `RedHatAI/Llama-3.3-70B-Instruct-FP8-dynamic`, maks. 32.768 tokens kontekst, værktøjskald virker). Tjek med `curl https://srvllm.dst.local/v1/models`. **Desuden kører (11-12-2026) fire vLLM-tjenester mere på srvllm1, som ikke er tilgængelige via `/v1`:** `qwen3.8-27b` (NVFP4, reasoning- og tool-parser slået til), `bge-reranker-v2-m3`, `bge-m3` og en kopi af qwen3.8 i Ollama (bf16, den OpenWebUI bruger). Porte og stier i proxyen er endnu ukendte |
| OpenWebUI | v0.12.2 ("DST AI", `https://ai.dst.local`). Bruger `qwen3.8:27b-mtp-bf16` i Ollama (GPU 1, 19 % på CPU pr. 11-12-2026, fordi GPU 1 også har en anden vLLM-model). MCP tilføjes under Administrator → Integrationer. **Når MCP-serveren kobles på, er det qwen3.8 og ikke llama-3.3, der kalder værktøjerne** |

Port 7861 (Gradio) og 7863 (web-chat med direkte dataadgang) bruges ikke længere. Begge er slettet.

## 2. Status

| Del | Status |
|---|---|
| Installation med uv fra Nexus | ✅ Kører. **Men** der ligger en `.venv` på G: (oprettet 10-12-2026). `start_session.ps1` sætter nu `UV_PROJECT_ENVIRONMENT`, så første `uv run` i en session laver det lokale miljø |
| Hemmeligheder i sessionen (`start_session.ps1`) | ⚠️ Lavet 11-12-2026. Læser `dst_assistant_2\hemmeligheder.py`. Testet i Windows PowerShell 5.1 med en dummyfil (korrekt fil, pladsholder og manglende fil), men ikke kørt på SRVPYTHON3 med den rigtige fil |
| ISO-indlæsning | ✅ ISO 42001: 40 filer, 880 chunks (43 sek., 10-12-2026) |
| ISO-chat | ⚠️ Teksterne i MCP-serveren, tilstandene og siden er rettet til ISO 42001 (10-12-2026). Ikke testet med de nye data |
| Help desk-indlæsning | ✅ 706 af 2000 sager (29 sek.). Frasorteret: 1165 uden brugbar løsning, 64 over loftet, 38 dubletter og 27 uløste. Alle 15 kategorier har mindst 13 sager |
| Help desk-chat | ✅ Testet i browseren (med 200-filen): "Word siger at produktet ikke er aktiveret" gav de rigtige sager. Ikke testet med 2000-filen |
| docx → markdown | ✅ 40 Word-filer konverteret. Flettede tabelceller skrives kun én gang. Billeder og tekstbokse kommer ikke med (dataene har kun ét billede) |
| Hændelseslog (`log\backend\`, `log\mcp\`) | ⚠️ Lavet 10-12-2026, ikke kørt. Kræver genstart af `start_alle.py`. **Tjek især, at `id` i `log\mcp\` ikke er `null`** ved spørgsmål fra siden (se afsnit 5) |
| Normal model (dropdown) | ⚠️ Ikke testet |
| OpenWebUI → MCP | ❌ Ikke sat op |
| Fast drift (Opgavestyring) | ❌ Ikke sat op |

## 3. Næste skridt (i rækkefølge)

1. **Test hændelsesloggen:** Genstart `start_alle.py`, stil et ISO-spørgsmål og et help desk-spørgsmål, og giv assistenten id'et. Tjek, at backend og MCP har samme id, at `afstand` står ved hvert træf, og at `Word er crashet` ikke længere giver dobbelte kilder.
2. **Test ISO-tilstanden med ISO 42001** efter genstart af `start_alle.py`, f.eks. "Må jeg bruge ChatGPT til fortrolige data?" (bør finde `AIMS-08-01_AI_Acceptable_Use_Policy.md`) og "Hvem godkender et nyt AI-system?". Tjek, at svaret er på dansk, og at modellen søger på engelsk (se `MCP-søgning:` i loggen). README trin 0 nævner stadig "markdown-filerne" i `iso_files`. Det skal rettes til Word-filerne.
3. Test Help desk med 2000-filen ("VPN virker ikke hjemmefra", "ny kollega på mandag", "kan jeg bruge Copilot til at skrive til en borger?", hvor det sidste bør bruge både help desk og ISO 42001) og test Normal model.
4. Start en session med `start_session.ps1`, og kør `uv sync --frozen` i den. Slet `.venv` på G:, når serverne er stoppet. Den er lavet før omdøbningen, så dens scripts peger stadig på den gamle sti.
5. Tilføj MCP-serveren i OpenWebUI. Begge værktøjer kommer med samme forbindelse.
6. Åbn porte i firewallen (7864 **og** 7865, og 7862 hvis OpenWebUI kører på en anden maskine), og lav én opgave i Opgavestyring med `start_alle.py`. Brug UNC-stien.
7. Kvalitetstest med 20–30 rigtige spørgsmål pr. tilstand.

**Idéer, der er drøftet, men ikke besluttet:**
- **Vidensartikler:** Lignende help desk-sager samles til én kort markdown-vejledning, der læses igennem af et menneske. Den indlæses som ISO-filerne. Det giver mere ensartede svar uden navne.
- **xlsx som input** (docx er løst med `konverter_docx.py`, se afsnit 4): xlsx kan læses som CSV med `openpyxl` (ca. 10 linjer).
- **`PGUSER` automatisk:** `forbind_som_ejer()` kunne bruge Windows-brugernavnet med små bogstaver, hvis `PGUSER` mangler.

## 4. Vigtige beslutninger og hvorfor

**Data og søgning**
- **bge-m3** som embedding-model: god til dansk, kan læse 8192 tokens og kræver ingen `query:`/`passage:`-præfikser. Den står kun ét sted (`faelles\llm.py`), så indlæsning og søgning altid bruger den samme.
- **Opdeling i chunks** ved markdown-overskrifter, med højst cirka 1500 tegn og 200 tegns overlap. Filnavn og overskriftssti embeddes sammen med teksten, men gemmes ikke i `content`.
- **Cosinus (`<=>`) med hnsw-indeks.** Personalehåndbogens gamle chat (et andet projekt) brugte `<->` og manglede `query:`-præfiks til e5. Det er ikke rettet, fordi det ligger uden for dette projekt.
- **Help desk: RAG, ikke fine-tuning.** Der er for få brugbare sager til træning. En trænet model kan ikke henvise til kilder og skal trænes igen for hver ny sag. Kun problemet (`Kategori > Emne: beskrivelse`) embeddes, fordi det ligner det, brugeren skriver. Løsningen gemmes i `content`.
- **Sorteringsregler for help desk** (detaljer i README). De blev udvidet efter gennemgang af 2000-filen, som havde nye tomme skabeloner ("Løst via telefon", "Se mail", "Koblet til MI-…"), uløste sager og mange ens løsninger. Med de gamle regler var 1016 sager blevet beholdt, heraf ca. 300 tomme. Loftet på 3 ens løsninger forhindrer, at f.eks. 7 sager om samme driftsforstyrrelse fylder alle søgeresultaterne.
- **docx konverteres til markdown i et separat trin** (`konverter_docx.py`) i stedet for at blive læst direkte i indlæsningen, så resultatet kan gennemses, og indlæsningen forbliver uændret. `python-docx` er valgt frem for `markitdown`, fordi den er lille (kun `lxml`) og fandtes på Nexus. Det kræver rigtige Word-overskriftstypografier. Billeder og tekstbokse går tabt. Scriptet stopper, hvis der ligger markdown-filer i `iso_files\`, som ikke kommer fra en docx, for indlæsningen tømmer tabellen og ville ellers blande gamle og nye procedurer.
- **ISO 42001 erstatter de tidligere ISO-procedurer** (10-12-2026). Tabel (`iso_procedure`), værktøj (`soeg_iso_procedurer`) og tilstand (`iso`) har beholdt navnene, så OpenWebUI og koden ikke skal ændres. Kun dataene og teksterne er skiftet. Dataene er syntetiske og på engelsk (skrevet som CBS), men assistenten svarer på dansk som Danmarks Statistik. Modellen bliver bedt om at søge på engelsk, fordi bge-m3 rammer bedst, når spørgsmål og tekst er på samme sprog.
- **Word-filer og markdown ligger i samme mappe** (`iso_files\`). Indlæsningen læser kun `.md`, så én mappe er nok, og hver markdown-fil ligger ved siden af den Word-fil, den kommer fra.
- **Udtræk før embedding** (`til_embedding.csv`, `frasorteret.csv`). Brugerens krav: Det skal kunne ses præcis, hvad der sendes til embedding.
- **Kildelisten laves af backenden** ud fra søgeresultatet og ikke af modellen, så filnavne og sagsnumre ikke kan opfindes. Kilderne nummereres fortløbende på tværs af flere søgninger.

**Arkitektur**
- **MCP-serveren er eneste vej til data.** Web-chatten er en "baby-OpenWebUI": backenden er MCP-klient og kører en værktøjsløkke (`list_tools` → model → `call_tool` → model, højst 3 runder). Det er bevidst ineffektivt, men let at forstå.
- **Én MCP-server med to værktøjer** i stedet for to servere: én port og én proces. OpenWebUI får begge værktøjer på samme forbindelse.
- **Tilstande (dropdown)** styres af `chatbot_backend\tilstande.py`: systemprompt og tilladte værktøjer pr. tilstand. Normal model går direkte til llama uden MCP. Kald til værktøjer, som ikke er tilladt, udføres ikke.
- **Frontend og backend er to servere.** Frontenden (`http.server`) sender kun `static\`. Backenden (FastAPI) har kun `/api/spoerg` og tillader CORS fra port 7864.
- **Hændelseslog med id pr. spørgsmål** (10-12-2026). Brugeren skulle sende screenshots, og oversigtsloggen viste hverken modellens svar undervejs, søgeresultaterne eller deres kvalitet. Nu logges hele forløbet som JSON-linjer, og id'et vises under svaret. **Én fil pr. komponent** (`backend`, `mcp`) i stedet for én fælles, fordi tre processer, der skriver store linjer til samme fil på et netværksdrev, kan blande linjerne. **JSON Lines**, fordi assistenten kan læse dem med PowerShell (`ConvertFrom-Json`) uden Python. **Afstanden logges, men vises ikke for modellen**, så modellens input ikke ændres. **Ingen automatisk sletning:** Det blev fravalgt, så oprydning sker manuelt.
- **Dublerede værktøjskald køres ikke igen** (10-12-2026). Llama kaldte samme help desk-søgning to gange, og kilderne blev nummereret to gange ([1]–[5] og [6]–[10]). Backenden husker nu (værktøj og argumenter) pr. spørgsmål.
- **Ventetekst på tid, ikke rigtig status.** Rigtig status ville kræve streaming, og det har brugeren fravalgt for at holde det simpelt.
- **`start_alle.py`** starter de tre servere som underprocesser i ét vindue, fordi brugeren kun kan have ét vindue åbent. Stopper én, stopper alle.
- **Ingen Gradio.** Den første chat var lavet med Gradio, men den blev fjernet, fordi den forvirrede.

**Struktur og drift**
- **Mappen er omdøbt fra `iso_procedure` til `dst_assistant`** (10-12-2026), fordi løsningen ikke længere kun handler om ISO. Tabellen `p1000044.iso_procedure`, logfilen `log\iso_procedure_log.txt` og pakkenavnet `iso-procedure` i `pyproject.toml` har beholdt navnet: tabellen ville kræve ny indlæsning og nye rettigheder, og de andre er ikke stier.
- **Undermapper i `indlaesning\`** (`iso\` og `help_desk\`). Data ligger ved siden af den indlæsning, der bruger dem.
- **Mapper med understreg**, fordi bindestreger ikke kan importeres. `mcp_server` og ikke `mcp`, fordi en mappe ved navn `mcp` skjuler pakken.
- **`mcp` version 2:** `from mcp.server.mcpserver import MCPServer`. Klientens felter hedder `server_info` og `input_schema`.
- **MCP-sikkerhed:** Bearer-token (`MCP_TOKEN`). DNS-rebinding-beskyttelsen er slået fra, så OpenWebUI kan bruge maskinnavn, domænenavn og IP.
- **Login:** Indlæsningen kører som `kmi` (Kerberos) og laver `SET ROLE p1000044_c`. `kmia` virker ikke fra serveren, for Kerberos-billetten tilhører KMI. MCP-serveren læser som `opslag`.
- **Hemmeligheder i `dst_assistant_2\hemmeligheder.py`, sat i sessionen af `start_session.ps1`** (11-12-2026). Filen ligger uden for projektmappen, så den ikke kommer med i zip-filer eller git, og så adgangen kan begrænses separat. Python-koden læser kun miljøvariabler (`faelles\konfiguration.py`) og kender ikke filens placering. Første udgave spurgte efter værdierne, men brugeren ville ikke indtaste dem hver gang. Scriptet læser kun linjer som `NAVN = "værdi"` for de fire kendte navne og viser aldrig værdierne. Det åbner en kommandoprompt (`cmd /k`) i samme vindue, fordi en PowerShell-proces ikke kan ændre miljøet i den `cmd`, der startede den, og fordi brugeren kun kan have ét vindue. `faelles\konfiguration.py` slår værdierne op, når de bruges, så indlæsningen ikke kræver `MCP_TOKEN`. Hver server tjekker ved opstart (`kraev()`) de værdier, den selv bruger. DPAPI-krypterede filer blev drøftet som alternativ, men fravalgt for at holde det enkelt.
- **`uv.lock` laves på serveren:** En låsefil lavet uden for DST peger på PyPI, og `--frozen` går så uden om Nexus, hvilket gav TLS-fejl.

## 5. Kendte problemer og risici

- **Navne i help desk-sager:** Hilsner og underskrifter fjernes, men ikke navne midt i teksten. Prompten beder modellen om ikke at nævne navne. Rigtige sager skal anonymiseres, før de lægges i `sager\`.
- **Dubletter og gamle udgaver blandt ISO-filerne:** Der er stadig navne som `... (8).md` og blandede formater (`ISO-22.5.14 ...` ved siden af `ISO-22-5-23-...`). Tjek, at hver procedure kun findes i én gældende udgave.
- **Fast drift og hemmeligheder:** `start_session.ps1` åbner en interaktiv prompt og kan ikke køres direkte af Opgavestyring. Det kan løses med en parameter, der kører `start_alle.py` i stedet for at åbne prompten. `setx` frarådes til hemmeligheder, fordi værdierne så står i klartekst i registreringsdatabasen.
- **Hemmelighedsfilen på fællesdrevet:** Alle med adgang til `dst_assistant_2` kan læse den, også en AI-assistent, der kører som brugeren. Begræns adgangen, og bed evt. Copilot-administratoren om content exclusion på mappen. `kode.txt` er ukendt for os og står ikke i `.gitignore`.
- **API-nøglen blev vist i en chatbesked** 11-12-2026. Rotér nøglen hos srvllm, og ret den i `dst_assistant_2\hemmeligheder.py`. Den gamle nøgle bør betragtes som kompromitteret.
- **Ingen login på chatbotten:** Alle, der kan nå port 7864 og 7865, kan bruge den.
- **Logfilerne** vokser hele tiden og indeholder spørgsmålene i klartekst. Hændelseslogs indeholder desuden hele svar, prompts og uddrag af help desk-sager. De slettes ikke automatisk.
- **Id'et i MCP-loggen** sendes via en `contextvars`-variabel, som token-tjekket (`KraevToken`) sætter ud fra headeren `X-Trace-Id`. Det virker kun, hvis MCP-biblioteket kører værktøjet i en opgave, der arver konteksten fra HTTP-kaldet. Det er ikke afprøvet. Er `id` `null` i `log\mcp\`, kan backenden og MCP-loggen stadig kobles via tidspunkt og søgetekst. Alternativet er at sende id'et som skjult værktøjsparameter.
- **Ikke testet med rigtige data:** Både ISO-testen og help desk-sagerne er afprøvet med enkelte spørgsmål. Help desk-sagerne er syntetiske.
