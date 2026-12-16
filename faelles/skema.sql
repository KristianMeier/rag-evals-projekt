-- Hele databasen: data til søgningen, loggen og eval-resultaterne. SQLite (data/rag.db).
-- Køres automatisk af faelles/db.py ved opstart. Alt er "if not exists", så det er ufarligt at køre igen.
-- Tidspunkter er tekst i UTC (2026-12-12T15:04:05.123Z).

---------------------------------------------------------------------------------------------------
-- DATA, der søges i (fyldes af indlæsningerne)
---------------------------------------------------------------------------------------------------

-- ISO 42001-dokumenterne
create table if not exists iso_procedure (
    id          integer primary key autoincrement,
    filnavn     text not null,
    overskrift  text,
    chunk_nr    int,
    content     text not null,
    embedding   blob                -- 1024 tal (float32) fra bge-m3
);

-- Help desk-sagerne
create table if not exists helpdesk_sager (
    id          integer primary key autoincrement,
    sagsid      text not null,
    kategori    text,
    emne        text,
    content     text not null,      -- problem + løsning, det modellen får at se
    embedding   blob                -- af "Kategori > Emne: problem"
);
create index if not exists helpdesk_sager_sagsid_idx on helpdesk_sager (sagsid);

-- Ordsøgning (hybrid search). FTS5 er SQLites indbyggede fuldtekstsøgning, og den rangerer med BM25.
-- rowid er id'et i tabellen ovenfor. Teksten er gjort til danske ordstammer af faelles/soegning.py ("printeren" og
-- "printere" bliver til "print"), fordi SQLite ikke selv kan dansk
create virtual table if not exists iso_procedure_ord using fts5(tekst, tokenize = "unicode61 remove_diacritics 0");
create virtual table if not exists helpdesk_sager_ord using fts5(tekst, tokenize = "unicode61 remove_diacritics 0");

---------------------------------------------------------------------------------------------------
-- EVALS: én række pr. testkørsel og én pr. score (fyldes fra trin 3-4 i eval-planen)
---------------------------------------------------------------------------------------------------

create table if not exists eval_koersler (
    id               integer primary key autoincrement,
    tid              text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    faerdig          text,
    navn             text not null,          -- fx "baseline" eller "K=10"
    beskrivelse      text,                   -- hvad blev ændret, og hvorfor
    dataset_version  text,                   -- fx "helpdesk-v0.1"
    konfiguration    text,                  -- JSON: model, prompt-hash, K, indeks-version ...
    status           text not null default 'koerer'   -- koerer | faerdig | fejl
);

create table if not exists eval_resultater (
    id           integer primary key autoincrement,
    koersel_id   int not null references eval_koersler(id) on delete cascade,
    testcase_id  text not null,              -- fx "helpdesk-happy-001"
    trace_id     text,                       -- svaret, der blev bedømt (se traces)
    scorer       text not null,              -- fx "recall_at_5", "faithfulness"
    score        real,           -- 0 til 1
    begrundelse  text,                       -- dommerens forklaring eller udregningen
    tid          text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);
create index if not exists eval_resultater_koersel_idx on eval_resultater (koersel_id);

---------------------------------------------------------------------------------------------------
-- LOG: alt, hvad systemet gør
---------------------------------------------------------------------------------------------------

-- Ét trace = ét spørgsmål hele vejen gennem systemet (fra chatten eller fra en eval-kørsel)
create table if not exists traces (
    id                    text primary key,       -- vises under svaret i chatten
    tid                   text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    kilde                 text not null,          -- chat | eval
    eval_koersel_id       int references eval_koersler(id) on delete set null,
    testcase_id           text,                   -- kun for kilde = eval
    tilstand              text,                   -- normal | iso | help_desk
    spoergsmaal           text not null,
    svar                  text,
    kilder                text,                  -- JSON: kildelisten under svaret
    status                text not null default 'koerer',   -- koerer | ok | fejl
    fejl                  text,
    -- Versionen af systemet, så to svar kan sammenlignes
    chat_model            text,
    temperatur            real,
    systemprompt          text,
    prompt_hash           text,                   -- de første 12 tegn af sha256(systemprompt)
    embed_model           text,
    -- Summer for hele spørgsmålet
    ms_ialt               int,
    antal_modelkald       int,
    antal_vaerktoejskald  int,
    tokens_ind            int,
    tokens_ud             int,
    pris_usd              real,
    soegemetode         text,     -- vektor | hybrid
    reranker            text      -- null = ingen, ellers modellens navn
);
create index if not exists traces_tid_idx on traces (tid desc);

-- Hvert trin i et trace: et kald til sprogmodellen eller et værktøjskald til MCP-serveren
create table if not exists trace_trin (
    id                integer primary key autoincrement,
    trace_id          text not null references traces(id) on delete cascade,
    nr                int not null,           -- rækkefølgen i tracet
    tid               text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    type              text not null,          -- modelkald | vaerktoejskald
    runde             text,                   -- 1, 2, 3 eller "afsluttende"
    ms                int,
    -- Modelkald
    tekst             text,                   -- modellens tekst (tom, hvis den kun kalder værktøjer)
    taenkning         text,                   -- modellens tænkning (reasoning), hvis den viser den
    vaerktoejskald    text,                  -- JSON: de værktøjer, modellen bad om
    finish_reason     text,
    tokens_ind        int,
    tokens_ud         int,
    tokens_taenkning  int,
    pris_usd          real,
    -- Værktøjskald
    vaerktoej         text,
    argumenter        text,                   -- JSON
    resultat          text,                   -- det, modellen fik tilbage
    tilladt           boolean,
    dublet            boolean
);
create index if not exists trace_trin_trace_idx on trace_trin (trace_id);

-- Hver søgning i MCP-serveren. Også søgninger fra andre MCP-klienter (de har intet trace_id)
create table if not exists soegninger (
    id           integer primary key autoincrement,
    tid          text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    trace_id     text,                          -- ingen fremmednøgle: søgningen kan komme udefra
    vaerktoej    text not null,                 -- soeg_iso_procedurer | soeg_helpdesk_sager
    soegetekst   text not null,                 -- det, modellen søgte på (ikke nødvendigvis brugerens ord)
    antal        int,
    embed_model  text,
    ms_embed     int,
    ms_db        int,
    ms_ialt      int,
    fejl         text,
    soegemetode         text,
    reranker            text,
    hentet              int,      -- kandidater hentet før fusion/reranking
    ms_rerank           int,
    rerank_pris_usd     real,
    -- Søgninger fra en eval-kørsel har intet trace, men peger på kørslen og testcasen
    eval_koersel_id     int references eval_koersler(id) on delete cascade,
    testcase_id         text
);
create index if not exists soegninger_eval_idx on soegninger (eval_koersel_id, testcase_id);
create index if not exists soegninger_trace_idx on soegninger (trace_id);
create index if not exists soegninger_tid_idx on soegninger (tid desc);

-- Træffene i en søgning, i den rækkefølge modellen fik dem
create table if not exists soege_traef (
    soegning_id  int not null references soegninger(id) on delete cascade,
    rang         int not null,                  -- 1 = bedste træf
    kilde        text,                          -- filnavn eller sagsid
    overskrift   text,
    afstand      real,                          -- cosinus-afstand: 0 = ens, 1 = intet til fælles
    uddrag       text,
    -- Hvordan træffet kom frem. Alle kandidater logges; kun rang <= soegninger.antal gik til modellen
    vektor_rang         int,      -- plads i vektorsøgningen
    ord_rang            int,      -- plads i ordsøgningen (kun hybrid)
    rrf_score           real,     -- sum af 1/(60 + plads) (kun hybrid)
    foer_rang           int,      -- plads før reranking
    rerank_score        real,     -- rerankerens score 0-1
    primary key (soegning_id, rang)
);

-- Hver indlæsning af data. Skiftes data eller embedding-model, ændres søgeresultaterne
create table if not exists indlaesninger (
    id           integer primary key autoincrement,
    tid          text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    tabel        text not null,
    antal        int,                           -- rækker indsat
    frasorteret  int,                           -- kun help desk
    embed_model  text,
    ms_ialt      int,
    fejl         text
);

-- Hver version af et dokument, der har været indlæst. En søgning på et tidspunkt brugte den version, der var indlæst
-- da og ikke erstattet endnu. Rækker slettes aldrig, så gamle svar kan spores
create table if not exists dokument_versioner (
    id           integer primary key autoincrement,
    tabel        text not null,                 -- iso_procedure | helpdesk_sager
    fil          text not null,
    kilde        text not null,                 -- lokal | azure (OneDrive via Microsoft Graph)
    version      text,                          -- OneDrives versionsnummer, eller filens fingeraftryk (sha256) for lokal
    indhold_id   text not null,                 -- ændres kun, når indholdet ændres (cTag i OneDrive)
    aendret      text,                          -- filens egen ændringsdato (lastModifiedDateTime)
    indlaest     text not null,
    erstattet    text                           -- null = den, der bruges nu
);
create index if not exists dokument_versioner_idx on dokument_versioner (tabel, fil, indlaest);

---------------------------------------------------------------------------------------------------
-- GENNEMGANG: kandidater til golden dataset (trin 3)
-- 1. evals/kandidater.py vælger frasorterede help desk-sager og kører dem gennem systemet
-- 2. Du læser svaret og skriver en note (fejlanalyse), og bekræfter eller retter Claudes forslag til facit
-- 3. De godkendte bliver til datasættet helpdesk-v0.1
---------------------------------------------------------------------------------------------------

create table if not exists kandidater (
    id                  text primary key,         -- fx "kand-001"
    tid                 text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    kilde_sagsid        text not null,            -- den frasorterede sag, spørgsmålet kommer fra
    kategori            text,
    emne                text,
    frasorteret_aarsag  text,                     -- hvorfor sagen ikke kom i indekset
    spoergsmaal         text not null,            -- det, der blev sendt til systemet
    original_loesning   text,                     -- sagens egen løsning og svar (ofte tomme), kun til orientering
    trace_id            text,                     -- systemets svar (se traces)
    vurdering           text,                     -- bestaaet | ikke_bestaaet (binært: var svaret godt nok?)
    note                text,                     -- din frie note: hvad gik godt eller galt? (open coding)
    gennemgaaet         text,     -- sat, når du har gemt en vurdering
    claude_behavior     text,     -- answer | refuse | clarify
    claude_note         text,     -- fx et hul i videnbasen
    claude_importeret   text,
    behavior            text,     -- dit valg, når ingen sag løser det: refuse | clarify
    split               text,     -- dev | test. Ligger fast, når den først er valgt
    facit_af            text      -- tom = dig. "fable-5.2" = nøglefakta og adfærd gennemgået af en model (importer_fable.py)
);

-- Nøglefakta: det, et rigtigt svar skal indeholde (facit til answer_correctness). Claude skriver et udkast ud fra
-- kernesagerne, og du godkender, retter eller afviser hvert faktum på Gennemgang-siden
create table if not exists noeglefakta (
    id            integer primary key autoincrement,
    kandidat_id   text not null references kandidater(id) on delete cascade,
    nr            int not null,             -- rækkefølge
    tekst         text not null,            -- den gældende tekst (din, hvis du har rettet)
    claude_tekst  text,                     -- Claudes forslag, så det kan ses, hvad du har ændret
    kilder        text,                     -- JSON: kernesagerne, faktummet bygger på
    status        text not null default 'forslag',  -- forslag | godkendt | afvist
    vurderet      text,                     -- sat, når du har taget stilling
    unique (kandidat_id, nr)
);

-- Online evals: rigtige svar fra chatten, bedømt i baggrunden af online_eval/worker.py. Backenden sender eventet
-- "svar.givet" til beskedkøen (faelles/koe.py), og workeren skriver resultatet her. Én række pr. svar (idempotens)
create table if not exists online_evals (
    trace_id      text primary key references traces(id),
    status        text not null,            -- i_koe | koerer | faerdig | fejlet | ikke_sendt (køen kunne ikke nås)
    faithfulness  real,                     -- null: intet at bedømme, eller dommeren fejlede
    begrundelse   text,                     -- dommerens påstande med ✓ og ✗
    dommer        text,
    pris_usd      real,
    forsoeg       int not null default 1,   -- leveringer fra køen, inkl. fejlede
    dubletter     int not null default 0,   -- samme besked modtaget igen, efter den var færdig. Bedømmes ikke igen
    fejl          text,                     -- seneste fejl
    modtaget      text not null default (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    faerdig       text
);

-- Pooling: de bedste træf fra flere søgemetoder samlet, så facit bliver (næsten) komplet.
-- Hver sag får en grad:  2 = kernesag (løser samme problem)  1 = nær variant eller delvis løsning  0 = ikke relevant
-- Kernesagerne bliver relevant_doc_ids i datasættet; 1 og 2 står i relevance_grades.
create table if not exists kandidat_pool (
    kandidat_id  text not null references kandidater(id) on delete cascade,
    sagsid       text not null,
    vektor_rang  int,          -- plads i vektorsøgning på spørgsmålet (bge-m3), hvis i top 5
    ord_rang     int,          -- plads i ordsøgning (FTS5), hvis i top 5
    model_rang   int,          -- bedste plads i modellens egne søgninger, hvis i top 5
    grad         int check (grad between 0 and 2),  -- dit mærke. null = ikke mærket endnu
    maerket      text,
    -- Claudes forslag (se evals/claude/prompt.md) ligger adskilt fra dine mærker, så enigheden kan måles
    claude_grad         int,      -- Claudes forslag 0-2. null = Claude har ikke set den
    claude_rang         int,      -- Claudes rækkefølge (1 = mest brugbar)
    claude_begrundelse  text,
    primary key (kandidat_id, sagsid)
);
