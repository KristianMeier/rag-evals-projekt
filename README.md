# ISO 42001 og help desk: RAG, MCP, chat og evals

Et RAG-system, der svarer på spørgsmål ud fra ISO 42001-dokumenter og løste help desk-sager, og et sæt værktøjer til at måle, hvor godt det gør det. Alt data er syntetisk.

Baggrund, status og beslutninger står i [UDVIKLERNOTER.md](UDVIKLERNOTER.md). Metoden til evals står i [docs/Eval handbook for LLM systems.md](docs/Eval%20handbook%20for%20LLM%20systems.md).

## Kom i gang på en ny computer

Du skal have Docker Desktop og git.

1. Hent projektet: `git clone https://github.com/KristianMeier/rag-evals-projekt.git`
2. Kopiér `.env.example` til `.env`, og udfyld `OPENROUTER_API_KEY` og `MCP_TOKEN` (eller brug Azure Key Vault, se nedenfor). Filen `.env` kommer aldrig i git, så det skal gøres på hver computer.
3. Start: `docker compose up -d --build`
4. Åbn http://localhost:7864

Data følger med i `data/rag.db`, så der skal ikke indlæses noget.

## Lokal eller Azure

[settings.py](settings.py) bestemmer for hver del, om den kører lokalt eller i Azure. Ret værdien, og kør `docker compose restart app`. Alle fem dele (secrets, dokumenter, søgning, monitorering og kø) er bygget i Azure og står på "azure". Har du ikke adgang til Azure, så sæt dem til "lokal" og brug `.env`.

Den sjette nøgle, `"orkestrering"`, vælger, hvem der kører agent-løkken i chatten. Se [Samme agent i fire frameworks](#samme-agent-i-fire-frameworks).

**Nøgler fra Azure Key Vault** (`"secrets": "azure"`):

1. Læg de to nøgler i vaulten som `OPENROUTER-API-KEY` og `MCP-TOKEN`. Key Vault tillader ikke understreg i navne.
2. Dit login skal have rollen **Key Vault Secrets User** på vaulten.
3. Skriv vaultens navn og dit tenant-id i `.env` (`AZURE_KEY_VAULT_NAVN` og `AZURE_TENANT_ID`).
4. Kør `.\azure-login.cmd`, og log ind i browseren.

Containeren kan ikke bruge et `az login` fra Windows, fordi det ligger krypteret til din Windows-bruger. Derfor gemmer scriptet et separat login i `%USERPROFILE%\.azure-rag-projekt`, som deles med containeren. Det er **ikke krypteret**, så del aldrig mappen. Slet den, når projektet er slut. Login med kode (`--use-device-code`) virker ikke, fordi Azures "security defaults" blokerer det.

## Skift mellem computere

Databasen er én fil, `data/rag.db` (SQLite). Den indeholder dokumenter, sager, log, dine mærker fra Gennemgang og alle eval-resultater. Du kan slette alt i Docker, uden at den forsvinder.

**Når du stopper på den ene computer:**

```powershell
docker compose stop
git add -A
git commit -m "Gem data"
git push
```

**Når du begynder på den anden:**

```powershell
docker compose stop
git pull
docker compose up -d --build
```

- **Arbejd kun på én computer ad gangen, og push, før du skifter.** Git kan ikke flette to udgaver af databasen. Er der ændret på begge, skal du vælge den ene, og arbejdet i den anden går tabt.
- **Stop containerne først**, så filen ikke gemmes eller udskiftes, mens der skrives i den.
- Alt i databasen kommer med, også spørgsmålene fra chatten. Skriv ikke noget fortroligt, hvis repoet er offentligt.

## Kommandoer

| Hvad | Kommando |
|---|---|
| Start | `docker compose up -d --build` |
| Stop | `docker compose stop` |
| Se konsollen | `docker compose logs -f app` |
| Indlæs ISO-dokumenterne igen | `docker compose run --rm app python -m indlaesning.iso.indlaes` |
| Se, hvilke help desk-sager der kommer med | `docker compose run --rm app python -m indlaesning.help_desk.indlaes --proeve` |
| Indlæs help desk-sagerne igen | `docker compose run --rm app python -m indlaesning.help_desk.indlaes` |
| Kopiér sager og ISO til Azure AI Search (når `"soegning": "azure"`) | `docker compose run --rm app python -m indlaesning.azure_search` |
| Importér Claudes forslag til facit | `docker compose run --rm app python -m evals.importer_claude` |
| Lav et udkast til datasæt | `docker compose run --rm app python -m evals.datasaet --udkast` |
| Lav en godkendt version | `docker compose run --rm app python -m evals.datasaet --version v0.1` |
| Godkend Claudes forslag samlet i en version | `docker compose run --rm app python -m evals.datasaet --version v0.2 --godkend-samlet` |
| Kør eval af søgningen | `docker compose run --rm app python -m evals.koer_soegning helpdesk-v0.1` |
| Kør eval af svarene (serverne skal køre) | `docker compose run --rm app python -m evals.koer_svar helpdesk-v0.1` |
| Kør eval af nej- og spørg-ind-spørgsmålene | `docker compose run --rm app python -m evals.koer_svar helpdesk-udkast3 --adfaerd nej` |
| Bedøm gamle kørsler med flere scorere (ingen nye spørgsmål) | `docker compose run --rm app python -m evals.efterbedoem 26 27 28 29 --scorere answer_correctness --facit helpdesk-udkast3` |
| Læg Claudes udkast til nøglefakta og nye nej-spørgsmål ind | `docker compose run --rm app python -m evals.importer_noeglefakta` |
| Læg Fable 5.2's gennemgang af udkastet ind (godkendt af model) | `docker compose run --rm app python -m evals.importer_fable` |
| Sammenlign de fire agent-varianter (koster ca. $0,10 for 20 spørgsmål) | `docker compose exec app python -m agent_varianter.sammenlign` |
| Prøv én variant på ét spørgsmål | `docker compose exec app python -m agent_varianter.pydantic_ai_agent "Min skærm er sort"` |
| Test modellen hos OpenRouter | `docker compose run --rm app python test-openrouter.py` |

Koden kopieres ind i imaget, så brug `--build` efter ændringer. Undtagelsen er `evals/` og `agent_varianter/`, som containeren læser direkte fra mappen.

## Opbygning

```
Browser ──► web (7864, nginx med Angular-siden) ──/api──► app (7865, backend) ──► OpenRouter (qwen 4)
                                                             │  │
                                                             │  └──► MCP-server (7862) ──► data/rag.db
                                                             │
                                                             └─"svar.givet"─► rabbitmq ──► worker (online evals)
```

| Mappe | Rolle |
|---|---|
| `frontend/` | Siden i Angular: Chat, Log, Søgninger, Gennemgang og Evals |
| `chatbot_backend/` | API'et og værktøjsløkken mod sprogmodellen. `tilstande.py` har systemprompt og tilladte værktøjer pr. tilstand |
| `mcp_server/` | Værktøjerne `soeg_iso_procedurer` og `soeg_helpdesk_sager`. Modellens eneste vej til data |
| `faelles/` | `soegning.py` (vektor, hybrid, reranker), `db.py` og `skema.sql` (databasen), `logning.py`, `llm.py` (embeddings) |
| `indlaesning/` | Fra dokumenter og CSV til databasen. Kildefilerne ligger i `iso/iso_files/` og `help_desk/sager/` |
| `evals/` | Kandidater, facit, datasæt og eval-kørsler |
| `agent_varianter/` | Help desk-agenten bygget fire gange: egen løkke, Pydantic AI, Claude Agent SDK og Microsoft Agent Framework. `faelles.py` har det, der er ens, og `sammenlign.py` måler dem |
| `online_eval/` | Workeren, der bedømmer chattens svar i baggrunden. Får beskeder fra køen i `faelles/koe.py` |
| `data/` | Databasen |

## Søgning

Vælges på chat-siden og i eval-kørslerne:

- **Vektor:** spørgsmål og sager bliver til vektorer med bge-m3, og de nærmeste findes (cosinus-afstand).
- **Hybrid:** vektorsøgning plus ordsøgning (BM25 i SQLite, med danske ordstammer), smeltet sammen med RRF.
- **Reranker:** Qwen3 Reranker 0.6B læser de 20 bedste og sorterer dem igen.

Modellen får de 5 bedste. Skiftes embedding-modellen i `faelles/llm.py`, skal begge tabeller indlæses igen.

## Data

**ISO-dokumenterne** ligger som Word og markdown i `indlaesning/iso/iso_files/`. Indlæsningen læser kun markdown og deler teksten ved overskrifter i stykker på op til cirka 1.500 tegn. En ny Word-fil laves til markdown med `indlaesning/iso/konverter_docx.py`. Word-filerne kopieres ikke ind i imaget, så scriptet skal have mappen med:

```powershell
docker compose run --rm -v ./indlaesning/iso/iso_files:/app/indlaesning/iso/iso_files app python -m indlaesning.iso.konverter_docx
```

**Help desk-sagerne** er CSV-filer (semikolon, UTF-8) i `indlaesning/help_desk/sager/` med kolonnerne `SagsID;Kategori;Emne;Beskrivelse;Løsning;Beskedtekst`. Indlæsningen sorterer fra:

1. sager uden en rigtig løsning ("Done", "Se mail", "Dublet af …", "virker efter genstart", kun et opklarende spørgsmål)
2. uløste sager ("Ingen svar fra bruger", "Afventer …")
3. dubletter og mere end 3 sager med præcis samme løsning

Af 2.000 sager beholdes 680. `indlaesning/help_desk/udtraek/` viser, hvad der kom med, og hvorfor resten blev sorteret fra. Reglerne står øverst i `indlaesning/help_desk/indlaes.py`.

### Dokumenter fra OneDrive (Microsoft Graph)

Med `"dokumenter": "azure"` i `settings.py` hentes filerne fra mappen `rag-projekt` i OneDrive, med undermappen `help_desk/sager` (CSV). ISO-dokumenterne er valgfri og lægges i `iso/iso_files` (Word). Det kræver en app-registrering for personlige Microsoft-konti med "Allow public client flows" og den delegerede rettighed `Files.Read`. Dens id skrives i `.env` som `GRAPH_CLIENT_ID`. Der er ingen client secret. Log ind én gang:

```powershell
docker compose run --rm app python -m indlaesning.graph
```

Derefter bruges de samme to indlæsningskommandoer som ellers. Kun nye, ændrede og slettede ISO-filer behandles. `--alle` tvinger det hele, fx når embedding-modellen er skiftet. Hver fils version gemmes i tabellen `dokument_versioner` og vises ved træffene i loggen, så et svar kan spores til den version, det byggede på.

### Søgning i Azure AI Search

Med `"soegning": "azure"` i `settings.py` henter søgningen kandidaterne fra Azure AI Search i stedet for SQLite. Navnet på søgetjenesten står i `.env` som `AZURE_SEARCH_NAVN`. API-nøgler er slået fra, så dit `az login` skal have rollerne Search Service Contributor og Search Index Data Contributor på tjenesten. `indlaesning/azure_search.py` kopierer rækkerne og vektorerne fra SQLite, så kør den efter hver indlæsning. Reranker, top-k og embedding-model er de samme som lokalt.

## Samme agent i fire frameworks

Help desk-agenten findes i fire udgaver i [agent_varianter/](agent_varianter/). Model (Claude Haiku 5.5 via Anthropic), systemprompt, de to MCP-værktøjer, søgning (hybrid + reranker), grænser (5 værktøjskald, 2000 tokens) og outputtypen `AgentSvar` står ét sted, i `faelles.py`. Kun frameworket er forskelligt. Gennemgang med kode, forskelle og resultater: [docs/agent_frameworks.html](docs/agent_frameworks.html).

| Værdi i settings.py | Fil | Løkken styres af |
|---|---|---|
| `"egen"` | `egen.py` (løkken er `besvar()` i `chatbot_backend/server.py`) | Min egen kode |
| `"pydantic_ai"` | `pydantic_ai_agent.py` | Pydantic AI, svaret valideres som en Pydantic-type |
| `"claude_agent_sdk"` | `claude_agent_sdk_agent.py` | Claude Code som bibliotek. Indbyggede værktøjer slået fra, en hook afviser og logger resten |
| `"ms_agent_framework"` | `ms_agent_framework_agent.py` | Microsoft Agent Framework med middleware omkring hvert kald |

- **Opsætning:** `ANTHROPIC_API_KEY` i `.env`. Den hentes altid fra `.env`, også når secrets kommer fra Key Vault.
- **I chatten:** sæt `"orkestrering"` i settings.py, og kør `docker compose restart app`. Det gælder kun tilstanden Help desk. Med en variant bruges dens model og faste søgning, uanset søgevalgene på siden. Tracet, kildelisten og online evals virker som ellers.
- **Eval-kørsler** gennem `evals.koer_svar` bruger altid `"egen"` (qwen), så kørslens konfiguration passer. De fire varianter måles med `agent_varianter.sammenlign`: én eval-kørsel pr. variant med de samme dommere som ellers.
- **Afhængigheder:** `claude-agent-sdk` har Claude Code indbygget (ca. 147 MB, ingen Node). Microsofts Anthropic-pakke er i beta.

## Log

Alt ligger i databasen og vises på siden under **Log** og **Søgninger**. Id'et under hvert svar i chatten fører til hele forløbet: modelkald, tænkning, søgninger, træf, tokens og pris.

Vil du se direkte i tabellerne, så åbn `data/rag.db` med en SQLite-udvidelse i VS Code eller DB Browser for SQLite. Åbn den skrivebeskyttet, mens containerne kører.

## Online evals og beskedkøen

Hvert svar fra chatten bedømmes i baggrunden, mens brugeren allerede har fået svaret. Backenden sender eventet `svar.givet` med trace-id'et til beskedkøen, og workeren i containeren `worker` lader dommeren bedømme faithfulness. Resultatet står i tabellen `online_evals`. Andelen, der bedømmes, står i `ONLINE_EVAL_ANDEL` i [settings.py](settings.py).

Siden **Beskedkø** (http://localhost:7864/koe) viser køen live (ventende beskeder, dead-letter, status for hvert svar), har en knap til redrive og forklarer teknikken. I **Log** har hvert chatsvar kolonnen *Online eval*: i kø → bedømmes → score (eller fejlet / ikke sendt).

Køen er enten RabbitMQ i Docker eller Azure Service Bus. Begge har samme grænseflade i [faelles/koe/](faelles/koe/), og `"koe"` i settings.py vælger.

- **Opsætning, RabbitMQ:** `RABBITMQ_KODE` i `.env`. Management-siden er på http://localhost:15672 (bruger `rag`).
- **Opsætning, Azure Service Bus:** et namespace i tier **Basic** med køen `online-eval` (max delivery count 10, lock duration 5 min). Se [infra/bicep/rag-projekt.bicep](infra/bicep/rag-projekt.bicep). Giv dit login rollen *Azure Service Bus Data Owner* på namespacet, skriv navnet i `.env` som `AZURE_SERVICEBUS_NAVN`, sæt `"koe": "azure"`, og kør `docker compose restart app worker`. Pris: 0,05 USD pr. million operationer, ingen fast pris.
- **Idempotens:** samme besked kan komme flere gange. Et svar, der allerede er bedømt, springes over og tælles i `dubletter`.
- **Retries:** fejler dommeren, prøves beskeden igen efter 2, 4, 8 og 16 sekunder.
- **Dead-letter:** efter 5 forsøg flyttes beskeden til køen `online-eval.dead`, og svaret får status `fejlet`.
- **Redrive**, når fejlen er rettet: `docker compose exec app python -c "from faelles import koe; print(koe.genkoer_dead('online-eval'))"`
- **Er køen nede,** får brugeren stadig sit svar. Det får status `ikke_sendt` og bliver ikke bedømt (en outbox-tabel ville løse det).
- **Stoppes workeren,** venter beskederne i køen, til den starter igen.

Test af fejl: `docker compose exec -e ONLINE_EVAL_TVING_FEJL=1 app python -m online_eval.worker` lader alle forsøg fejle.

## Fejlfinding

| Fejl | Løsning |
|---|---|
| Siden kan ikke åbnes | Er Docker Desktop startet? Kør `docker compose up -d`. Containerne starter selv sammen med Docker, medmindre du har stoppet dem |
| Siden viser fejl lige efter start | Vent cirka 10 sekunder. Backenden er længere om at starte end siden |
| `Miljøvariablen ... mangler` | `.env` mangler eller er ikke udfyldt. Se `.env.example` |
| `Ikke logget ind i Azure` | Kør `.\azure-login.cmd`. Appen starter selv igen bagefter |
| `Ingen adgang til ... i Key Vault` | Dit login mangler rollen Key Vault Secrets User. En ny rolle kan være nogle minutter om at virke |
| `402` fra OpenRouter | Kontoen mangler penge |
| `database is locked` | Et andet program har åbnet `data/rag.db` og skriver i den. Luk det |
| Git melder konflikt i `data/rag.db` | Behold din egen med `git checkout --ours data/rag.db` eller den hentede med `git checkout --theirs data/rag.db`, og commit |
| Et svar er forkert eller mærkeligt | Klik på id'et under svaret, og se, hvad modellen søgte på og fik tilbage |
| En port er optaget | Et andet program bruger 7862, 7864 eller 7865. Ret det første tal i portlinjen i `docker-compose.yml` |
