# ISO 42001 og help desk – søgning, MCP og chatbot

> Skal projektet videreudvikles? Læs **UDVIKLERNOTER.md**. Den beskriver status, næste skridt og baggrunden for de vigtigste valg. Denne README beskriver, hvordan løsningen er bygget, installeres, køres og fejlfindes.

> **Flyttet fra DST til Docker (december 2026).** Projektet kører nu lokalt i Docker, og sprogmodellerne hentes fra OpenRouter. Afsnittene længere nede om SRVPYTHON3, srvllm, Kerberos, `start_session.ps1`, rollen `p1000044_c` og OpenWebUI beskriver den gamle opsætning på DST.

Løsningen besvarer spørgsmål ud fra dokumenterne til AI-ledelsessystemet (AIMS) efter ISO/IEC 42001 og tidligere, løste help desk-sager. På siden vælger brugeren i en dropdown mellem **Normal model** (ingen søgning), **ISO 42001 (AI)** og **Help desk**.

> **Testdata:** ISO 42001-dokumenterne er syntetiske (40 Word-filer på engelsk, skrevet som om de var fra Statistics Netherlands/CBS). Help desk-sagerne er også syntetiske. Prompten til dokumenterne ligger i `docs\syntetisk-iso-42001-data-prompt.md`.

- **Kørsel:** Docker (`docker-compose.yml`): containeren `app` kører de tre servere via `start_alle.py`, og `db` er Postgres med pgvector
- **Hemmeligheder:** `.env` i projektmappen (`OPENROUTER_API_KEY`, `MCP_TOKEN`, `PG_BRUGER`, `PG_KODE`). Må aldrig i git
- **Database:** databasen `rag` i containeren `db`, tabellerne `iso_procedure` og `helpdesk_sager` (oprettes af `db/init.sql`)
- **Sprogmodeller (OpenRouter):** embeddings `baai/bge-m3`, svar `qwen/qwen4-35b-a3b`

## Kør i Docker (hurtig start)

**Første gang:** byg, start databasen og indlæs data (vektorerne fra DST er ikke flyttet med):

```powershell
docker compose up -d db
docker compose run --rm app python -m indlaesning.iso.indlaes
docker compose run --rm app python -m indlaesning.help_desk.indlaes
```

**Hver gang:**

| Hvad | Kommando |
|---|---|
| Start chat og MCP-server (alle tre servere) | `docker compose up --build` → åbn http://localhost:7864 |
| Stop | Ctrl+C, eller `docker compose down` |
| Konvertér nye Word-filer til markdown | `docker compose run --rm app python -m indlaesning.iso.konverter_docx` |
| Indlæs ISO 42001-dokumenterne igen | `docker compose run --rm app python -m indlaesning.iso.indlaes` |
| Se, hvilke help desk-sager der kommer med (uden at indlæse) | `docker compose run --rm app python -m indlaesning.help_desk.indlaes --proeve` |
| Indlæs help desk-sagerne igen | `docker compose run --rm app python -m indlaesning.help_desk.indlaes` |
| Test modellen hos OpenRouter | `docker compose run --rm app python test-openrouter.py` |
| Slet databasen og start forfra | `docker compose down -v` |

Koden kopieres ind i imaget, så kør med `--build` efter ændringer. Logfilerne ligger stadig i `log\` i projektmappen.

## Hurtig start på DST (gammel opsætning)

**1. Start sessionen** i en kommandoprompt på SRVPYTHON3:

```bat
G:
cd \servicedesk\Administration\Udvikling\dst_assistant
powershell -NoProfile -ExecutionPolicy Bypass -File start_session.ps1
```

Prompten skal nu starte med `[dst_assistant]`. Står der noget andet, f.eks. `(dst-statistik-produktion-2026)`, er sessionen ikke startet. Så mangler nøgler og `PGUSER`.

**2. Kør det, du skal**, i den samme prompt og altid fra projektmappen:

| Hvad | Kommando |
|---|---|
| Start chat og MCP-server (alle tre servere) | `uv run python start_alle.py` → åbn http://srvpython3:7864 |
| Konvertér nye Word-filer til markdown | `uv run python -m indlaesning.iso.konverter_docx` |
| Indlæs ISO 42001-dokumenterne | `uv run python -m indlaesning.iso.indlaes` |
| Se, hvilke help desk-sager der kommer med (uden at indlæse) | `uv run python -m indlaesning.help_desk.indlaes --proeve` |
| Indlæs help desk-sagerne | `uv run python -m indlaesning.help_desk.indlaes` |

Stop serverne med Ctrl+C. Luk sessionen med `exit`.

**Tre regler, der undgår de fleste fejl:**
- Brug altid `uv run python`, ikke `uv` eller `python` alene.
- Brug altid `-m` og punktummer, uden `.py`: `-m indlaesning.iso.indlaes`, ikke `indlaesning\iso\indlaes.py`.
- Stå altid i projektmappen og ikke i en undermappe. Ellers kan Python ikke finde `faelles`.

Første gang skal tabellerne oprettes og miljøet installeres. Se "Kom i gang" nedenfor.

## Opbygning

| Mappe | Rolle | Port | Starter med |
|---|---|---|---|
| `indlaesning\iso\` | Word (`iso_files\`) → markdown → chunks → bge-m3 → `iso_procedure`. Køres, når procedurerne ændres | – | `uv run python -m indlaesning.iso.indlaes` |
| `indlaesning\help_desk\` | CSV (`sager\`) → sortering → bge-m3 → `helpdesk_sager`. Køres, når der kommer nye sager | – | `uv run python -m indlaesning.help_desk.indlaes` |
| `mcp_server\` | Den **eneste** vej til data. Værktøjerne `soeg_iso_procedurer` og `soeg_helpdesk_sager` | 7862 | `uv run python -m mcp_server.server` |
| `chatbot_backend\` | API: tager imod spørgsmål og tilstand, taler med llama-3.3-70b og MCP-serveren | 7865 | `uv run python -m chatbot_backend.server` |
| `chatbot_frontend\` | Sender kun siden (`static\index.html`) til browseren | 7864 | `uv run python -m chatbot_frontend.server` |
| `faelles\` | `konfiguration.py` (hemmeligheder fra miljøvariabler), `logning.py` og `llm.py` (embedding-model og database), som alle bruger | – | – |

```
Browser ──(1) hent side──────────► chatbot_frontend (7864)
   │
   └──(2) POST /api/spoerg────────► chatbot_backend (7865) ──► llama-3.3-70b: "spørgsmål + tilladte værktøjer"
        (spørgsmål + tilstand)            │      ◄── "kald soeg_iso_procedurer('AI impact assessment')"
                                          ├────► mcp_server (7862) ──► bge-m3 + pgvector
                                          │      ◄── afsnit/sager med kilder
                                          ├────► llama-3.3-70b: "her er resultatet"
   ◄──────────────────────────────────────┘      ◄── færdigt svar

OpenWebUI ───────────────────────────────────► mcp_server (7862)   (samme MCP-server)
```

**Alt startes fra projektmappen med `-m`.** Så kan Python finde `faelles` og de andre mapper. Køres en fil direkte (f.eks. `python mcp_server\server.py`), fejler `from faelles import ...`.

## Filer

| Fil | Indhold |
|---|---|
| `indlaesning\iso\indlaes.py` | Læser markdown-filerne, laver embeddings og fylder `iso_procedure` |
| `indlaesning\iso\iso_files\` | ISO 42001-dokumenterne som Word-filer og de konverterede markdown-filer ved siden af (i undermapper) |
| `indlaesning\iso\konverter_docx.py` | Konverterer Word-filerne i `iso_files\` til markdown-filer ved siden af dem (se "Når procedurerne eller sagerne ændres") |
| `indlaesning\iso\opret_tabel.sql` | Opretter `iso_procedure` og indeks og giver `opslag` og `kmi` de nødvendige rettigheder |
| `indlaesning\help_desk\indlaes.py` | Læser CSV-filerne, sorterer ubrugelige sager fra, skriver udtræk, laver embeddings og fylder `helpdesk_sager` |
| `indlaesning\help_desk\sager\` | Help desk-sagerne som CSV (semikolon). Kolonner: `SagsID;Kategori;Emne;Beskrivelse;Løsning;Beskedtekst` |
| `indlaesning\help_desk\opret_tabel.sql` | Opretter `helpdesk_sager` og indeks og giver `opslag` læseret |
| `indlaesning\help_desk\udtraek\` | Laves af indlæsningen: `til_embedding.csv` og `frasorteret.csv` (se "Help desk-sager") |
| `indlaesning\help_desk\arkiv\` | Gamle CSV-filer, som ikke skal indlæses (indlæsningen læser kun `sager\`) |
| `mcp_server\server.py` | MCP-serveren med værktøjerne `soeg_iso_procedurer` og `soeg_helpdesk_sager` og token-tjek |
| `mcp_server\soeg_iso.py` | Søgningen i ISO 42001-dokumenterne |
| `mcp_server\soeg_help_desk.py` | Søgningen i help desk-sagerne |
| `chatbot_backend\server.py` | Backend-serveren: `POST /api/spoerg` og værktøjsløkken mod llama og MCP |
| `chatbot_backend\tilstande.py` | De tre tilstande (normal, iso, help_desk): systemprompt og tilladte værktøjer |
| `chatbot_frontend\server.py` | Frontend-serveren: Pythons indbyggede webserver, der kun sender `static\` |
| `chatbot_frontend\static\index.html` | Siden: et felt, en knap, dropdown'en og svaret |
| `start_session.ps1` | Læser API-nøgle og MCP-token fra `dst_assistant_2\hemmeligheder.py` og sætter dem og `PGUSER` m.fl. i sessionen. Køres hver gang, du åbner SRVPYTHON3 (trin 3) |
| `start_alle.py` | Starter alle tre servere i ét vindue og stopper dem igen med Ctrl+C |
| `faelles\konfiguration.py` | Læser API-nøgle, MCP-token og databasebruger fra miljøvariablerne. Stopper med en tydelig besked, hvis en mangler |
| `faelles\logning.py` | Oversigtslog til `log\iso_procedure_log.txt` og hændelseslog som JSON-linjer i `log\backend\` og `log\mcp\` (se "Logning") |
| `faelles\llm.py` | Embedding-modellen (`EMBED_MODEL`), databaseforbindelsen og den fælles søgning. Modellen står kun her |
| `pyproject.toml` | Pakker og pakkekilde (DST Nexus) til uv |
| `uv.lock` | Låste versioner. **Laves på serveren med `uv lock`, er ikke med i zip-filen** |
| `.gitignore` | Holder hemmeligheder, log og miljø ude af git |
| `UDVIKLERNOTER.md` | Status, næste skridt, beslutninger og risici. Til den, der udvikler videre |
| `.github\copilot-instructions.md` | Arbejdsform og faldgruber til Copilot. Læses automatisk af Copilot i VS Code |
| `log\iso_procedure_log.txt` | Oversigtsloggen, som oprettes automatisk |
| `log\backend\`, `log\mcp\` | Hændelseslogs (én `.jsonl` pr. dag), som oprettes automatisk. Hele forløbet pr. spørgsmål, fundet via id'et under svaret |

## Kom i gang

Trinene virker i en **helt tom mappe**.

**0. Læg filerne på plads.** Pak `dst_assistant.zip` ud i projektmappen, så filerne ligger direkte i `G:\servicedesk\Administration\Udvikling\dst_assistant` (ikke i en undermappe `dst_assistant\dst_assistant`). Kopiér markdown-filerne ind i `indlaesning\iso\iso_files` og help desk-CSV-filerne ind i `indlaesning\help_desk\sager`. Der må ikke ligge en gammel `.venv` eller `uv.lock` i mappen.

> **Databasen er allerede sat op?** Hvis tabellen findes og er fyldt, kan du springe trin 1 og 4 over. Det er tilfældet ved en ren start af mappen, hvor kun koden skiftes ud.

**1. Opret tabellerne** ved at køre `indlaesning\iso\opret_tabel.sql` og `indlaesning\help_desk\opret_tabel.sql` i databasen. Det skal kun gøres én gang. ISO-tabellen ser sådan ud:

```sql
SET ROLE p1000044_c;

create table p1000044.iso_procedure (
    id          serial primary key,
    filnavn     text not null,
    overskrift  text,
    chunk_nr    int,
    content     text not null,
    embedding   vector(1024)
);

-- Gør søgningen hurtig (cosinus-afstand)
create index on p1000044.iso_procedure
    using hnsw (embedding vector_cosine_ops);

-- MCP-serveren læser som opslag
grant usage on schema p1000044 to opslag;
grant select on p1000044.iso_procedure to opslag;

-- Indlæsningen kører som kmi på SRVPYTHON3 og skal kunne skifte til projektrollen
grant p1000044_c to kmi;
```

Help desk-tabellen (`p1000044.helpdesk_sager`) har kolonnerne `sagsid`, `kategori`, `emne`, `content` og `embedding`. Den får også et hnsw-indeks og `grant select ... to opslag`.

**2. Læg hemmelighederne i** `\\nas1\data\servicedesk\Administration\Udvikling\dst_assistant_2\hemmeligheder.py`, altså i mappen `dst_assistant_2` ved siden af projektmappen. Filen ligger uden for projektet, så den kommer hverken med i zip-filer eller i git:

```python
SRVLLM_API_KEY = "..."   # nøgle til srvllm.dst.local
MCP_TOKEN = "..."        # adgangsnøgle til MCP-serveren
```

`PG_BRUGER` og `PG_KODE` kan også stå der. Ellers bruges `opslag`/`opslag`. Andre linjer ignoreres. Et nyt MCP-token laves med `uv run python -c "import secrets; print(secrets.token_urlsafe(32))"`. Skifter du tokenet, skal det også rettes i OpenWebUI.

**3. Start en session** hver gang, du åbner SRVPYTHON3. Fra en kommandoprompt i projektmappen:

```bat
G:
cd \servicedesk\Administration\Udvikling\dst_assistant
powershell -NoProfile -ExecutionPolicy Bypass -File start_session.ps1
```

`start_session.ps1` læser `SRVLLM_API_KEY` og `MCP_TOKEN` fra filen i trin 2 (værdierne vises ikke) og sætter dem som miljøvariabler sammen med `PGUSER=kmi` og `UV_PROJECT_ENVIRONMENT`. Mangler filen eller en af de to værdier, stopper scriptet med en besked. Derefter åbner den en kommandoprompt i projektmappen i samme vindue. Prompten starter med `[dst_assistant]`, så det er tydeligt, at sessionen er sat op. Alt i resten af denne vejledning køres i den prompt. Skriv `exit` for at lukke sessionen. Så forsvinder værdierne igen.

Første gang (og når pakkerne ændres) skal miljøet laves:

```bat
uv lock
uv sync --frozen
```

- `UV_PROJECT_ENVIRONMENT` lægger Python-miljøet lokalt på serveren og ikke på G:. Et miljø på et netværksdrev er langsomt og kan låse filer for kolleger.
- `PGUSER=kmi` er nødvendig, fordi databasen bruger Kerberos (se "Login" nedenfor).
- Den fælles læsebruger (`opslag`/`opslag`) står som standard i `faelles\konfiguration.py`, fordi den ikke er hemmelig. Den kan overskrives med miljøvariablerne `PG_BRUGER` og `PG_KODE`.
- Mangler en værdi, stopper scriptsene med `Miljøvariablen ... mangler`. Indlæsningen kræver kun `SRVLLM_API_KEY` og `PGUSER`.
- `uv lock` laver `uv.lock` med links til DST's Nexus (`srvnexus1.dst.dk`). Det skal kun gøres første gang, og når pakkerne ændres.
- `uv sync --frozen` installerer præcis de versioner, der står i `uv.lock`, og henter selv Python 3.12 fra jeres interne spejl, hvis den mangler.

**4. Konvertér og indlæs ISO 42001-dokumenterne og help desk-sagerne:**

```bat
uv run python -m indlaesning.iso.konverter_docx
uv run python -m indlaesning.iso.indlaes
uv run python -m indlaesning.help_desk.indlaes --proeve
uv run python -m indlaesning.help_desk.indlaes
```

`--proeve` skriver kun udtrækket (`indlaesning\help_desk\udtraek\`) og rører hverken embedding eller database. Se `til_embedding.csv` og `frasorteret.csv` igennem, før du kører uden `--proeve`.

Tjek resultatet i databasen:

```sql
select filnavn, count(*) from p1000044.iso_procedure group by filnavn;
select kategori, count(*) from p1000044.helpdesk_sager group by kategori;
```

**5. Start de tre servere** fra projektmappen. Alle tre kan startes i ét vindue:

```bat
uv run python start_alle.py
```

Stop dem alle med Ctrl+C. Hvis én af serverne stopper, stopper `start_alle.py` også de to andre. Fejlen står i vinduet og i loggen.

Under fejlfinding kan de også startes hver for sig i hvert sit vindue:

```bat
uv run python -m mcp_server.server
uv run python -m chatbot_backend.server
uv run python -m chatbot_frontend.server
```

Åbn `http://srvpython3:7864`.

**6. Åbn portene** i Windows-firewallen. Kør PowerShell som administrator:

```powershell
New-NetFirewallRule -DisplayName "ISO chatbot frontend" -Direction Inbound -LocalPort 7864 -Protocol TCP -Action Allow
New-NetFirewallRule -DisplayName "ISO chatbot backend" -Direction Inbound -LocalPort 7865 -Protocol TCP -Action Allow
New-NetFirewallRule -DisplayName "ISO MCP" -Direction Inbound -LocalPort 7862 -Protocol TCP -Action Allow
```

- **Port 7864 og 7865 skal begge være åbne.** Browseren henter siden fra 7864 og sender spørgsmålet direkte til 7865.
- **Port 7862** behøver kun at være åben, hvis OpenWebUI kører på en anden maskine. Backenden kalder MCP-serveren på `localhost`.
- Test fra din egen pc med `Test-NetConnection srvpython3 -Port 7864` (og `-Port 7865`) i PowerShell. `TcpTestSucceeded : False` betyder, at firewall-reglen mangler.

## Chatbotten ("baby-OpenWebUI")

**Frontend-serveren (`chatbot_frontend\server.py`)** bruger Pythons indbyggede webserver og sender kun indholdet af `static\`. Den ved intet om sprogmodeller, MCP eller databasen. Kildekoden kan ikke hentes udefra.

**Siden (`static\index.html`)** er et felt, en knap og en dropdown under feltet med **Normal model** (standard), **ISO 42001 (AI)** og **Help desk**. Mens der ventes, skifter teksten hvert 3. sekund ("Forstår spørgsmålet" → "Søger i kilderne" → "Læser de fundne afsnit" → "Skriver svaret"), og der vises antal sekunder. Ved Normal model står der kun "Tænker". Skiftene sker på tid og viser ikke, hvad backenden faktisk gør. Det ville kræve streaming. Siden opdateres først, når svaret kommer. Siden finder selv backenden på samme maskine på port 7865 (`location.hostname`), så den virker, uanset om man bruger `srvpython3`, det fulde domænenavn eller IP-adressen.

**Tilstande (`chatbot_backend\tilstande.py`):** Siden sender `tilstand` med spørgsmålet. Hver tilstand har sin egen systemprompt og en liste over de MCP-værktøjer, modellen må bruge:

| Tilstand | Værktøjer | Kildeliste |
|---|---|---|
| `normal` (Normal model) | ingen. Spørgsmålet går direkte til llama uden MCP | nej |
| `iso` (ISO 42001 (AI)) | `soeg_iso_procedurer` (søger på engelsk, svarer på dansk) | ja |
| `help_desk` (Help desk) | `soeg_helpdesk_sager` og `soeg_iso_procedurer` (spørgsmål om regler for brug af AI) | ja |

En ukendt eller manglende tilstand behandles som `normal`. Ny tilstand: tilføj den i `tilstande.py` og som `<option>` i `index.html`.

**Backend-serveren (`chatbot_backend\server.py`)** har kun `POST /api/spoerg`, og den har **ingen direkte adgang** til databasen. For hvert spørgsmål:
1. Slår tilstanden op. Har den ingen værktøjer, sendes spørgsmålet direkte til llama, og trin 2–4 springes over.
2. Forbinder den til MCP-serveren med `MCP_TOKEN`, henter værktøjerne (`list_tools`) og beholder kun dem, tilstanden tillader.
3. Oversætter dem til OpenAI's `tools`-format (begge bruger JSON Schema) og sender spørgsmål og værktøjer til llama-3.3-70b.
4. Hvis modellen svarer med et værktøjskald, udføres det på MCP-serveren (`call_tool`), og resultatet sendes tilbage til modellen. Det gentages højst 3 gange. Kald til værktøjer, tilstanden ikke tillader, udføres ikke.
5. Sender modellens svar til browseren som `{"svar": "...", "kilder": [...]}`.

**Kildehenvisninger:** Søgeresultatet fra MCP-serveren er nummereret (`[1] Kilde: fil – overskrift` eller `[1] Kilde: Sag INC240025 – Software > Office aktivering`). Backenden nummererer kilderne fortløbende, hvis modellen søger flere gange, og beder modellen henvise med `[1]`, `[2]` osv. i teksten. Kildelisten under svaret laves af backenden ud fra søgeresultatet og ikke af modellen, så filnavnene altid er rigtige. Den viser de kilder, svaret henviser til. Henviser svaret ikke til nogen, vises alle fundne kilder.

Den henter værktøjerne igen ved hvert spørgsmål og laver to modelkald. Det er ikke effektivt, men det er let at følge.

**CORS:** Siden og API'et ligger på hver sin port, og browseren opfatter det som to forskellige "origins". Backenden tillader derfor kald fra sider på port 7864 og kun dem.

**Krav:** vLLM på srvllm skal kunne kalde værktøjer. llama-3.3-70b skal være startet med `--enable-auto-tool-choice --tool-call-parser llama3_json`. Hvis "Native" function calling virker i OpenWebUI, er det på plads.

Der skal ikke bruges IIS, nginx eller Node.js. **IIS er ikke installeret på SRVPYTHON3** (`sc query W3SVC` giver fejl 1060, tjekket 10-12-2026). Hvis I senere ønsker én pæn adresse med HTTPS, kan IT sætte en reverse proxy (f.eks. IIS med URL Rewrite og ARR) foran begge porte.

## Help desk-sager

Help desk-tilstanden søger i tidligere, løste sager. Modellen er **ikke trænet** på sagerne. Den finder lignende sager via søgning (RAG), præcis som med ISO 42001-dokumenterne, og kan derfor henvise til sagsnumre.

**Data:** CSV-filer i `indlaesning\help_desk\sager\` (semikolon, UTF-8) med kolonnerne `SagsID;Kategori;Emne;Beskrivelse;Løsning;Beskedtekst`. Alle `.csv`-filer i mappen læses.

**Sortering** (`indlaesning\help_desk\indlaes.py`). Mange sager er lukket med "Done", "Løst via telefon" eller "Se mail" og siger intet om løsningen. De sorteres fra, før noget embeddes:
1. **Rens** `Beskrivelse`, `Løsning` og `Beskedtekst`: En første linje som "Hej", "Hej Trine!" eller "Hej Mette," fjernes. Sidste afsnit fjernes, hvis det er en hilsen eller underskrift, dvs. starter med "Mvh", "Vh", "Venlig hilsen", "Hilsen", "God dag", "Tak!" eller "/". En underskrift på samme linje fjernes også ("Det virker nu. /Kim", "Klaret. Mvh Kim"). Mellemrum og linjeskift samles.
2. **Normalisering til sammenligning:** små bogstaver, uden tegnsætning og uden et indledende "hej". Så fanges "Done :)", "Done." og "Hej, det er lavet nu." også.
3. **Uløste sager** (`ULOESTE`) sorteres helt fra: løsningen er "Ingen svar fra bruger – lukket", "Kunne ikke genskabe fejlen" eller starter med "Afventer".
4. En løsning er **ubrugelig**, hvis den har færre end 3 ord (`MIN_ORD`) eller matcher et mønster i `TOMME_LOESNINGER`. Mønstrene er: done/afsluttet/fixet/ok/løst/lukket/udført/klaret/ordnet/lavet/dublet (evt. "det er … nu"), "Løst via telefon/ved fjernsupport/sammen med bruger", "Hjulpet bruger", "Bruger løste selv", "Se mail", "Vejledning sendt", "Se KB…", "Koblet til MI-…/phishing-sag", "Det burde virke nu (sig til hvis ikke)", "Det virker nu" og "Som aftalt i telefonen er det løst nu".
5. En sag **beholdes**, hvis `Løsning` eller `Beskedtekst` er brugbar. Er begge brugbare, kommer begge med.
6. **Tom beskrivelse** ("Som emnet siger", "se emne" eller under 3 ord): `Emne` bruges som problem.
7. **Dubletter** (samme emne, problem og løsning efter rens) fjernes. Den første beholdes.
8. **Højst 3 sager med samme løsning** (`MAKS_SAMME_LOESNING`). Ellers fylder f.eks. 7 ens sager om samme driftsforstyrrelse alle søgeresultaterne.

Med `lillans_logistikfirma_syntetisk_helpdesk_sager_2000.csv` beholdes ca. 700 af 2000 sager. Den første testfil med 200 sager, som også findes i 2000-filen, ligger i `indlaesning\help_desk\arkiv\` og indlæses ikke.

**Udtræk:** Før der embeddes, skriver indlæsningen to filer i `indlaesning\help_desk\udtraek\`. De er semikolon-separerede og kan åbnes i Excel:
- `til_embedding.csv` (`SagsID;Kategori;Emne;embed_tekst;content`): præcis det, der sendes til bge-m3 (`embed_tekst`), og det, der gemmes og vises for modellen (`content`).
- `frasorteret.csv` (`SagsID;Kategori;Emne;Årsag`): hver frasorteret sag og hvorfor, f.eks. "Ingen brugbar løsning (Løsning='Done', Beskedtekst=tom)", "Uløst sag (…)", "Dublet af INC240093" eller "Samme løsning findes allerede i 3 sager (…)".

**Hvad embeddes:** Kun problemet (`Kategori > Emne: beskrivelse`), for det ligner det, brugeren skriver. `content` er `Problem: …`, `Løsning (IT): …` og `Svar til brugeren: …`.

**Kør først med `--proeve`.** Den skriver kun udtrækket. Se `frasorteret.csv` igennem, og ret `TOMME_LOESNINGER`, `ULOESTE`, `MIN_ORD` eller `MAKS_SAMME_LOESNING`, hvis gode sager er sorteret fra, eller tomme sager er sluppet igennem.

**Navne:** Rensningen fjerner hilsner og underskrifter, men ikke navne midt i teksten (f.eks. "godkendelse fra Lars Petersen"). Systemprompten beder modellen om ikke at nævne navne. Ved rigtige sager bør navne og telefonnumre fjernes, før CSV-filen lægges i `sager\`. `udtraek\` står i `.gitignore`.

**Nye sager:** Læg CSV-filen i `sager\`, og kør indlæsningen igen. Tabellen tømmes og fyldes forfra. Serverne skal ikke genstartes.

## OpenWebUI via MCP

MCP-serveren gør ISO-søgningen og help desk-søgningen til værktøjer, som jeres egne modeller i OpenWebUI kan kalde. Begge værktøjer kommer med samme MCP-forbindelse.

**1. Tilføj serveren i OpenWebUI** (kræver administrator): Administratorindstillinger → **Integrationer** → **+**
- **Type:** MCP (Streamable HTTP). Ikke OpenAPI
- **URL:** `http://srvpython3:7862/mcp`. Hvis OpenWebUI ikke kan slå `srvpython3` op, så brug det fulde domænenavn eller IP-adressen
- **Godkendelse:** Bearer, med samme token som `MCP_TOKEN`
- Gem, og tjek, at forbindelsen bliver grøn

**2. Giv en model værktøjet:** Arbejdsområde → Modeller → vælg (eller opret) f.eks. "AI-assistent" baseret på jeres rigtige model → sæt flueben ved værktøjet **ISO 42001 og help desk** (giver både `soeg_iso_procedurer` og `soeg_helpdesk_sager`) → under Avancerede parametre sættes **Function Calling** til **Native** → gem. Styr evt. adgangen, så kun de rette grupper kan se modellen.

**3. Test:** Stil modellen spørgsmålet "Må jeg bruge ChatGPT til fortrolige data?". Svaret bør henvise til `08_Use_of_AI_Systems\AIMS-08-01_AI_Acceptable_Use_Policy.md`, og loggen får en linje `MCP-søgning: ...`.

Bemærk:
- Kald uden korrekt token afvises med 401. DNS-rebinding-beskyttelsen i MCP-pakken er slået fra, så OpenWebUI kan bruge både maskinnavn, domænenavn og IP. Adgangen styres i stedet med tokenet.
- Serveren bruger `mcp` version 2 (`from mcp.server.mcpserver import MCPServer`). Eksempler på nettet med `FastMCP` er til version 1 og virker ikke uden ændringer.
- Mappen hedder `mcp_server` og **ikke** `mcp`. En mappe ved navn `mcp` ville skjule pakken `mcp`, så serveren ikke kan starte.

## Ren start af mappen

Hvis mappen er rodet med gamle udgaver, så start forfra med koden uden at røre databasen:

1. **Gem** markdown-filerne (`indlaesning\iso\iso_files`) og help desk-CSV-filerne (`indlaesning\help_desk\sager`). Hemmelighederne ligger i `dst_assistant_2` og røres ikke. Gem evt. også logfilen.
2. **Slet** alt andet i mappen, også `.venv`, `__pycache__` og `uv.lock`.
3. Følg "Kom i gang" fra trin 0, og spring trin 1 og 4 over.

## Når procedurerne eller sagerne ændres

Læg de nye eller rettede markdown-filer i `indlaesning\iso\iso_files` og kør ISO-indlæsningen igen (trin 4). Nye help desk-sager lægges i `indlaesning\help_desk\sager\`, og gamle filer flyttes til `arkiv\`, før help desk-indlæsningen køres. Tabellen tømmes og fyldes forfra. Serverne behøver ikke at blive genstartet.

**Word-filer (.docx):** ISO-dokumenterne leveres som Word-filer i `indlaesning\iso\iso_files\` (undermapper er tilladt). Konvertér dem til markdown, før ISO-indlæsningen køres:

```bat
uv run python -m indlaesning.iso.konverter_docx
```

- Hver markdown-fil skrives ved siden af sin Word-fil med samme navn. Indlæsningen læser kun `.md`, så Word-filerne kan blive liggende. En eksisterende markdown-fil overskrives. Se filerne igennem, før du kører ISO-indlæsningen.
- Overskrifter kræver Words overskriftstypografier (Overskrift 1–6/Heading 1–6, Titel). Punkt- og talopstillinger bliver til `-` og `1.`, og tabeller bliver til markdown-tabeller. Billeder, tekstbokse, fodnoter samt sidehoved og -fod kommer ikke med.
- Scriptet stopper, hvis `iso_files\` indeholder markdown-filer, der ikke kommer fra en docx. Flyt de gamle filer til `indlaesning\iso\arkiv\` først, så gamle og nye procedurer ikke indlæses sammen.
- Kræver pakken `python-docx` (`uv add python-docx`).

**Zip-filen** indeholder ingen hemmeligheder. De ligger i `dst_assistant_2\hemmeligheder.py`.

## Fast drift (Opgavestyring)

Serverne stopper, når kommandoprompten lukkes. Skal de køre fast, så opret **én** opgave i Opgavestyring (Task Scheduler):

- **Udløser:** ved opstart
- **Handling:** program `uv` med argumenterne `run python start_alle.py`. **Start i projektmappen**, ellers finder Python ikke mapperne
- **Genstart:** Under Indstillinger sættes "Hvis opgaven mislykkes, genstart hvert" til f.eks. 1 minut. `start_alle.py` stopper alle tre servere, hvis én af dem går ned
- **Miljø:** `SRVLLM_API_KEY`, `MCP_TOKEN`, `UV_PROJECT_ENVIRONMENT` og `PGUSER=kmi` skal være sat for den konto, der kører opgaven. `start_session.ps1` åbner en interaktiv prompt og kan derfor ikke bruges direkte. **Ikke løst endnu** (se UDVIKLERNOTER)

**Vigtigt:** Drevbogstaver som G: findes normalt ikke i planlagte opgaver. Brug i stedet den fulde netværkssti (UNC): `\\nas1\data\servicedesk\Administration\Udvikling\dst_assistant`. I en kommandoprompt kan du ikke `cd` til en UNC-sti. Brug `pushd \\nas1\...` i stedet. Den tilslutter et midlertidigt drev. Kontoen, der kører opgaven, skal også have læseadgang til mappen.

## Sådan virker det

**Indlæsning af ISO** (`indlaesning\iso\indlaes.py`):
- Scriptet læser alle `.md`-filer i `indlaesning\iso\iso_files` og undermapper. I tabellen gemmes filnavnet i forhold til `iso_files`, så det er ligegyldigt, hvor mappen ligger.
- Teksten deles ved markdown-overskrifter. Lange sektioner deles ved afsnit på op til cirka 1500 tegn (`MAX_TEGN`), med 200 tegns overlap (`OVERLAP`).
- Filnavn og overskriftssti (f.eks. "Indkøb > Godkendelse") kommer med i den tekst, der embeddes, men ikke i `content`. Det giver bedre søgetræf.
- Ved start tjekker scriptet, at `bge-m3` findes på serveren. Hvis ikke, logger det en advarsel og viser de embedding-modeller, der findes. På srvllm hedder modellen `bge-m3:latest`.
- **Tidsforbrug:** Første kørsel (130 filer, 1.088 chunks) tog 90 sekunder med `BATCH = 16`. srvllm kører på to H100, så det meste af tiden går med kald over netværket. Hæv `BATCH` til f.eks. `64` for færre kald.

**Login:**
- Indlæsningen logger ind via `pg_service.conf` (`udv_d0003`) med din egen bruger og skifter derefter til projektrollen med `SET ROLE p1000044_c`.
- Databasen bruger **Kerberos (GSSAPI)**, så den kender dig på din Windows-identitet. På SRVPYTHON3 er du `dstlm01\kmi`, så databasebrugeren skal være `kmi` med små bogstaver. Uden `PGUSER` sender PostgreSQL `KMI` med store bogstaver, og den rolle findes ikke.
- `kmi` er medlem af projektrollen (`grant p1000044_c to kmi;`, kørt som kmia). Uden det fejler `SET ROLE`.
- **Brug ikke `kmia`** på serveren. Med Kerberos kan du kun logge ind som den Windows-bruger, du er logget på som.
- Hverken `p1000044_c` (en gruppe-rolle uden login) eller `opslag` (kan kun læse) kan bruges til indlæsningen.
- MCP-serveren læser som `opslag`/`opslag` (standard i `faelles\konfiguration.py`) og behøver kun `select`-rettighed.

**Søgning** (`faelles\llm.py`, brugt af `mcp_server\soeg_iso.py` og `mcp_server\soeg_help_desk.py`):
- Spørgsmålet embeddes med bge-m3. De nærmeste rækker (standard 5, højst 10) findes med cosinus-afstand (`<=>`), som passer til hnsw-indekset:

```sql
select filnavn, overskrift, content
from p1000044.iso_procedure
order by embedding <=> %s::vector
limit 5;
```

- Afsnittene og sagerne returneres nummererede med filnavn/overskrift eller sagsnummer/emne, så modellen kan henvise til kilderne.

## Logning

Der er to slags log, begge i `log\` og begge skrevet via `faelles\logning.py`:

| Log | Til | Indhold |
|---|---|---|
| `log\iso_procedure_log.txt` | Mennesker: et hurtigt overblik | Én linje pr. hændelse (`logning()`) |
| `log\backend\ÅÅÅÅ-MM-DD.jsonl` og `log\mcp\ÅÅÅÅ-MM-DD.jsonl` | Fejlsøgning: hele forløbet for et spørgsmål | Én JSON-linje pr. hændelse (`log_haendelse()`) |

### Oversigtsloggen (`iso_procedure_log.txt`)

Den fungerer som PowerShell-funktionen `Logning`: tidspunkt plus besked, tilføjet nederst i filen i UTF-8. Beskederne vises også i konsollen.

- **Indlæsning:** start, antal chunks per fil (ISO) eller antal beholdte og frasorterede sager (help desk), totaler, varighed, og fejl med fuld traceback.
- **MCP-server:** opstart og hver søgning (`MCP-søgning [id]: ...` og `MCP-help desk-søgning [id]: ...`) med kilder og tid. Fejl logges med traceback.
- **Backend:** opstart og hvert spørgsmål (`Web-MCP-spørgsmål [id] (tilstand): ...`) med de værktøjskald, modellen lavede, og tiden. Fejl logges med traceback (`WEB-MCP FEJL [id]`).
- **Frontend:** kun opstart.
- **Fejl under indlæsning:** Alt rulles tilbage, også `truncate`, så tabellen beholder de gamle data.
- **Ingen markdown-filer:** Tabellen røres ikke, og der logges en advarsel.
- **Slå filen fra** med `logning(..., skriv_log=False)`. Så vises beskeden kun i konsollen, ligesom `$WriteLog = $false` i PowerShell.

### Hændelsesloggen (`log\backend\` og `log\mcp\`)

Hvert spørgsmål får et **id på 6 tegn** (f.eks. `a3f9c2`), som vises med grå skrift under svaret på siden. Backenden sender id'et med til MCP-serveren i headeren `X-Trace-Id`, så begge logs bruger samme id. Der kommer én fil pr. dag pr. komponent. Hver proces skriver kun i sin egen fil, så linjerne ikke blandes.

| Komponent | `type` | Felter |
|---|---|---|
| backend | `opstart` | model, temperatur, maks. runder og alle tilstande med deres prompt og værktøjer |
| backend | `spoergsmaal` | tilstand, spørgsmål, model, temperatur, hele systemprompten og de tilladte værktøjer |
| backend | `model_svar` | runde (1, 2, 3 eller `afsluttende`), modellens tekst, de værktøjskald den beder om, `finish_reason`, tokens ind/ud, ms |
| backend | `vaerktoej` | runde, navn, argumenter, `tilladt`, `dublet` og **hele resultatteksten**, som modellen fik (med kildenumrene), ms |
| backend | `svar` | det endelige svar, kildelisten til siden, alle kilder, antal værktøjskald, samlet tid |
| backend | `fejl` | fejl og traceback |
| mcp | `opstart` | port, embedding-model, tabeller |
| mcp | `soegning` | id, værktøj, søgetekst, antal, `ms_embed`, `ms_db`, og for hvert træf: rang, kilde, overskrift, **afstand** og de første 200 tegn |
| mcp | `fejl` | værktøj, søgetekst, fejl og traceback |

- **Afstand** er cosinus-afstanden mellem søgeteksten og træffet (0 = ens). Er alle træf langt væk, har søgningen ikke fundet noget relevant, og modellen har fået de mindst dårlige. Afstanden vises kun i loggen, ikke for modellen.
- **Dubletter:** Beder modellen om nøjagtig samme søgning igen, køres den ikke. Modellen får i stedet at vide, at resultatet står ovenfor (`"dublet": true` i loggen). Det forhindrer dobbelte kilder.
- **Søgninger fra OpenWebUI** har `"id": null`, fordi OpenWebUI ikke sender `X-Trace-Id`.
- **Llama har ingen skjult tankegang.** Det, der kan ses, er dens tekst og valg i hver runde (`model_svar`).
- Fejler skrivningen af hændelsesloggen, vises det kun i konsollen. Svaret til brugeren påvirkes ikke.

**Find et forløb ud fra id'et** (PowerShell, fra projektmappen):

```powershell
Get-Content log\backend\*.jsonl, log\mcp\*.jsonl -Encoding UTF8 | ConvertFrom-Json | Where-Object id -eq 'a3f9c2' | Sort-Object tid | Format-List
```

**Oprydning:** Hændelseslogs slettes ikke automatisk. De indeholder spørgsmål, svar og uddrag af help desk-sager i klartekst. Slet gamle filer i `log\backend\` og `log\mcp\` manuelt, f.eks. dem, der er ældre end 30 dage.

## Fejlfinding

| Fejl | Løsning |
|---|---|
| `ADVARSEL: Ingen markdown-filer fundet i ...\indlaesning\iso\iso_files` | Markdown-filerne ligger ikke i `indlaesning\iso\iso_files`. Flyt dem derhen |
| `ADVARSEL: Ingen CSV-filer fundet i ...\indlaesning\help_desk\sager` | Læg help desk-CSV-filen i `indlaesning\help_desk\sager` |
| `KeyError: 'Løsning'` (eller en anden kolonne) ved help desk-indlæsning | CSV-filen har ikke de forventede kolonner, eller den er ikke semikolon-separeret/UTF-8. Gem den fra Excel som "CSV UTF-8 (semikolonsepareret)" |
| `ModuleNotFoundError: No module named 'faelles'` | Scriptet er startet forkert. Start fra projektmappen med `uv run python -m mappe.fil`, f.eks. `uv run python -m mcp_server.server` |
| `ModuleNotFoundError: No module named 'indlaesning.indlaes'` | ISO-indlæsningen er flyttet. Brug `uv run python -m indlaesning.iso.indlaes` |
| `Miljøvariablen ... mangler` | Sessionen er ikke startet med `start_session.ps1`, eller du er i et andet vindue. Se trin 3. Prompten skal starte med `[dst_assistant]` |
| `ADVARSEL: bge-m3 står ikke på serverens modelliste` | Ret `EMBED_MODEL` i `faelles\llm.py` til det navn, der står i loggen. På srvllm hedder den `bge-m3:latest`. Indlæs derefter begge tabeller igen |
| `permission denied for table iso_procedure` eller `helpdesk_sager` | Kør `grant`-linjerne fra den tilhørende `opret_tabel.sql` |
| `role "KMI" does not exist` | `PGUSER` er ikke sat. Start sessionen med `start_session.ps1` (trin 3), eller kør `set PGUSER=kmi` |
| `permission denied to set role "p1000044_c"` | Brugeren er ikke medlem af projektrollen. Kør `grant p1000044_c to kmi;` som en bruger, der må give rollen videre (f.eks. kmia), eller bed DBA'en |
| `GSSAPI authentication failed for user "..."` | `PGUSER` passer ikke til den Windows-bruger, du er logget ind som (`whoami`). På SRVPYTHON3 skal det være `kmi` |
| `relation "p1000044.iso_procedure" does not exist` | Kør `indlaesning\iso\opret_tabel.sql` |
| `relation "p1000044.helpdesk_sager" does not exist` (i loggen som `MCP FEJL ved help desk-søgning`) | Kør `indlaesning\help_desk\opret_tabel.sql` og help desk-indlæsningen |
| `uv` advarer om et andet aktivt miljø (f.eks. `dst-statistik-produktion-2026`) | Ufarligt, for `uv run` bruger alligevel projektets eget miljø. Skriv eventuelt `deactivate` først |
| `uv` skriver `Creating virtual environment at: .venv` | `UV_PROJECT_ENVIRONMENT` er ikke sat i vinduet. Start sessionen med `start_session.ps1` (trin 3), og slet `.venv` på G: |
| `psycopg2` vil ikke installere | `uv remove psycopg2` og derefter `uv add psycopg2-binary`. Koden er den samme |
| `invalid peer certificate: UnknownIssuer` ved `uv sync` | DST bruger sine egne certifikater. `native-tls = true` i `pyproject.toml` får uv til at bruge Windows' certifikater |
| `Failed to download` fra `files.pythonhosted.org` | `uv.lock` peger på PyPI i stedet for Nexus. Slet `uv.lock` og kør `uv lock` på serveren |
| Ventetiden står stille (sekunderne tæller ikke længere) | Backenden kan ikke nås. Kører `chatbot_backend.server`? Er port 7865 åben? Tryk F12 i browseren og se under "Console" |
| Fejl om CORS i browserens konsol | Siden er ikke hentet fra port 7864. Brug `http://srvpython3:7864` |
| Siden viser "Der skete en fejl" | Notér id'et under svaret, og find `"type":"fejl"` med det id i `log\backend\` (se "Logning") |
| Et svar er forkert eller mærkeligt | Notér id'et under svaret, og se hele forløbet i `log\backend\` og `log\mcp\`: hvad modellen søgte efter, hvad den fik, og afstanden for hvert træf |
| `WEB-MCP FEJL` med `ConnectError` | MCP-serveren kører ikke. Start `mcp_server.server` |
| `WEB-MCP FEJL` med `401` | `MCP_TOKEN` passer ikke. Begge servere læser den fra sessionen, så start dem fra samme `[dst_assistant]`-prompt |
| `WEB-MCP FEJL` med `"auto" tool choice requires --enable-auto-tool-choice` | vLLM på srvllm er ikke sat op til værktøjskald. Bed om, at llama-3.3-70b startes med `--enable-auto-tool-choice --tool-call-parser llama3_json` |
| Loggen viser `værktøjskald: ingen` på ISO- eller help desk-spørgsmål | Modellen valgte ikke at søge. Gør prompten for tilstanden i `chatbot_backend\tilstande.py` skarpere. Står der `(normal)` i loggen, var dropdown'en sat til Normal model |
| Siden kan ikke nås fra andre pc'er | Åbn port 7864 og 7865 i firewallen (trin 6) |
| En port er optaget | Ret `PORT` øverst i den pågældende `server.py`. Ændrer du backendens port, så ret også `BACKEND` i `index.html` og CORS-reglen i backenden. Ændrer du MCP-porten, så ret `MCP_URL` i backenden |
| OpenWebUI kan ikke forbinde til MCP-serveren | Kører `mcp_server.server`? Er port 7862 åben? Er typen sat til MCP (Streamable HTTP), og slutter URL'en på `/mcp`? |
| `401` i OpenWebUI | Tokenet i OpenWebUI passer ikke med `MCP_TOKEN` |
| Modellen i OpenWebUI bruger ikke værktøjet | Sæt flueben ved værktøjet på modellen, og sæt Function Calling til Native |
| Første svar er meget langsomt | Normalt, for serveren skal først indlæse modellen |

## Gode råd

**Model og data**
- **Én model per indeks.** Vektorer fra forskellige modeller kan ikke blandes. Skifter du embedding-model, skal alt indlæses igen, og kolonnens dimension skal måske ændres. bge-m3 giver 1024 dimensioner.
- **Samme model ved indlæsning og søgning.** Det sikres ved, at `EMBED_MODEL` kun står ét sted: `faelles\llm.py`.
- bge-m3 kræver ikke præfikser som `query:` og `passage:`.
- **Én gældende udgave per procedure.** Gamle udgaver og dubletter får modellen til at blande dem sammen.
- **Test kvaliteten** med 20–30 rigtige spørgsmål, før du stoler på resultaterne.

**Mapper og navne**
- Brug understreg, ikke bindestreg, i mappenavne. Python kan ikke importere fra `chat-bot-backend`.
- Kald aldrig en mappe det samme som en pakke, der bruges (f.eks. `mcp`, `openai` eller `fastapi`).

**uv**
- Brug altid `uv run` foran kommandoer. Alternativt kan du aktivere miljøet med `%LOCALAPPDATA%\uv-envs\dst_assistant\Scripts\activate`.
- Pakker hentes fra DST's Nexus (`srvnexus1.dst.dk`), ikke direkte fra PyPI. Det står i `pyproject.toml` og i miljøvariablen `UV_INDEX_URL` på serveren.
- Brug `uv sync --frozen` i drift. Den ændrer ikke låsefilen.
- Tilføj en pakke med `uv add <pakke>`. Opdatér alle pakker med `uv lock --upgrade` og test, før det tages i brug.
- Miljøet er holdt lille: `sentence-transformers` og PyTorch er ikke med, fordi embeddings laves på srvllm.

**Sikkerhed**
- Hemmeligheder står kun i `\\nas1\data\servicedesk\Administration\Udvikling\dst_assistant_2\hemmeligheder.py` og aldrig i projektmappen eller i selve scriptsene. Under kørsel findes de som miljøvariabler i den session, `start_session.ps1` åbner.
- Filen ligger på fællesdrevet. Begræns adgangen til `dst_assistant_2` under Egenskaber → Sikkerhed, så kun du og den konto, der kører serverne, kan læse den. Indsæt aldrig værdierne i chats eller mails.
- `.gitignore` holder `log\` og miljøet ude af git.
- Chatbotten har ingen login. Alle, der kan nå port 7864 og 7865, kan bruge den.
- Spørgsmålene logges i klartekst, og logfilen ligger også på fællesdrevet. Det er fint til interne ISO 42001-spørgsmål. Hvis brugerne kan skrive personoplysninger, så overvej at logge færre detaljer.
- Logfilen vokser hele tiden. Ryd den op en gang imellem, eller omdøb den månedligt (f.eks. `iso_procedure_log_2026-12.txt`).
