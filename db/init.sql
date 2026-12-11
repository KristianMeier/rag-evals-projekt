-- Hele databasen: data til søgningen, loggen og eval-resultaterne.
-- Køres automatisk af Postgres-containeren første gang (tom database). Alle sætninger bruger
-- "if not exists", så filen også kan køres igen på en database, der allerede findes:
--     docker compose exec -T db psql -U rag -d rag < db/init.sql

create extension if not exists vector;

---------------------------------------------------------------------------------------------------
-- DATA, der søges i (fyldes af indlæsningerne)
---------------------------------------------------------------------------------------------------

-- ISO 42001-dokumenterne
create table if not exists iso_procedure (
    id          serial primary key,
    filnavn     text not null,
    overskrift  text,
    chunk_nr    int,
    content     text not null,
    embedding   vector(1024)
);
create index if not exists iso_procedure_embedding_idx
    on iso_procedure using hnsw (embedding vector_cosine_ops);  -- hurtig cosinus-søgning

-- Help desk-sagerne
create table if not exists helpdesk_sager (
    id          serial primary key,
    sagsid      text not null,
    kategori    text,
    emne        text,
    content     text not null,      -- problem + løsning, det modellen får at se
    embedding   vector(1024)        -- af "Kategori > Emne: problem"
);
create index if not exists helpdesk_sager_embedding_idx
    on helpdesk_sager using hnsw (embedding vector_cosine_ops);

---------------------------------------------------------------------------------------------------
-- EVALS: én række pr. testkørsel og én pr. score (fyldes fra trin 3-4 i eval-planen)
---------------------------------------------------------------------------------------------------

create table if not exists eval_koersler (
    id               serial primary key,
    tid              timestamptz not null default now(),
    faerdig          timestamptz,
    navn             text not null,          -- fx "baseline" eller "K=10"
    beskrivelse      text,                   -- hvad blev ændret, og hvorfor
    dataset_version  text,                   -- fx "helpdesk-v0.1"
    konfiguration    jsonb,                  -- model, prompt-hash, K, indeks-version ...
    status           text not null default 'koerer'   -- koerer | faerdig | fejl
);

create table if not exists eval_resultater (
    id           serial primary key,
    koersel_id   int not null references eval_koersler(id) on delete cascade,
    testcase_id  text not null,              -- fx "helpdesk-happy-001"
    trace_id     text,                       -- svaret, der blev bedømt (se traces)
    scorer       text not null,              -- fx "recall_at_5", "faithfulness"
    score        double precision,           -- 0 til 1
    begrundelse  text,                       -- dommerens forklaring eller udregningen
    tid          timestamptz not null default now()
);
create index if not exists eval_resultater_koersel_idx on eval_resultater (koersel_id);

---------------------------------------------------------------------------------------------------
-- LOG: alt, hvad systemet gør
---------------------------------------------------------------------------------------------------

-- Ét trace = ét spørgsmål hele vejen gennem systemet (fra chatten eller fra en eval-kørsel)
create table if not exists traces (
    id                    text primary key,       -- vises under svaret i chatten
    tid                   timestamptz not null default now(),
    kilde                 text not null,          -- chat | eval
    eval_koersel_id       int references eval_koersler(id) on delete set null,
    testcase_id           text,                   -- kun for kilde = eval
    tilstand              text,                   -- normal | iso | help_desk
    spoergsmaal           text not null,
    svar                  text,
    kilder                jsonb,                  -- kildelisten under svaret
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
    pris_usd              double precision
);
create index if not exists traces_tid_idx on traces (tid desc);

-- Hvert trin i et trace: et kald til sprogmodellen eller et værktøjskald til MCP-serveren
create table if not exists trace_trin (
    id                serial primary key,
    trace_id          text not null references traces(id) on delete cascade,
    nr                int not null,           -- rækkefølgen i tracet
    tid               timestamptz not null default now(),
    type              text not null,          -- modelkald | vaerktoejskald
    runde             text,                   -- 1, 2, 3 eller "afsluttende"
    ms                int,
    -- Modelkald
    tekst             text,                   -- modellens tekst (tom, hvis den kun kalder værktøjer)
    taenkning         text,                   -- modellens tænkning (reasoning), hvis den viser den
    vaerktoejskald    jsonb,                  -- de værktøjer, modellen bad om
    finish_reason     text,
    tokens_ind        int,
    tokens_ud         int,
    tokens_taenkning  int,
    pris_usd          double precision,
    -- Værktøjskald
    vaerktoej         text,
    argumenter        jsonb,
    resultat          text,                   -- det, modellen fik tilbage
    tilladt           boolean,
    dublet            boolean
);
create index if not exists trace_trin_trace_idx on trace_trin (trace_id);

-- Hver søgning i MCP-serveren. Også søgninger fra andre MCP-klienter (de har intet trace_id)
create table if not exists soegninger (
    id           serial primary key,
    tid          timestamptz not null default now(),
    trace_id     text,                          -- ingen fremmednøgle: søgningen kan komme udefra
    vaerktoej    text not null,                 -- soeg_iso_procedurer | soeg_helpdesk_sager
    soegetekst   text not null,                 -- det, modellen søgte på (ikke nødvendigvis brugerens ord)
    antal        int,
    embed_model  text,
    ms_embed     int,
    ms_db        int,
    ms_ialt      int,
    fejl         text
);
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
    primary key (soegning_id, rang)
);

-- Hver indlæsning af data. Skiftes data eller embedding-model, ændres søgeresultaterne
create table if not exists indlaesninger (
    id           serial primary key,
    tid          timestamptz not null default now(),
    tabel        text not null,
    antal        int,                           -- rækker indsat
    frasorteret  int,                           -- kun help desk
    embed_model  text,
    ms_ialt      int,
    fejl         text
);

---------------------------------------------------------------------------------------------------
-- GENNEMGANG: kandidater til golden dataset (trin 3)
-- 1. evals/kandidater.py vælger frasorterede help desk-sager og kører dem gennem systemet
-- 2. Du læser svaret og skriver en note (fejlanalyse), og bekræfter eller retter Claudes forslag til facit
-- 3. De godkendte bliver til datasættet helpdesk-v0.1
---------------------------------------------------------------------------------------------------

create table if not exists kandidater (
    id                  text primary key,         -- fx "kand-001"
    tid                 timestamptz not null default now(),
    kilde_sagsid        text not null,            -- den frasorterede sag, spørgsmålet kommer fra
    kategori            text,
    emne                text,
    frasorteret_aarsag  text,                     -- hvorfor sagen ikke kom i indekset
    spoergsmaal         text not null,            -- det, der blev sendt til systemet
    original_loesning   text,                     -- sagens egen løsning og svar (ofte tomme), kun til orientering
    trace_id            text,                     -- systemets svar (se traces)
    vurdering           text,                     -- bestaaet | ikke_bestaaet (binært: var svaret godt nok?)
    note                text,                     -- din frie note: hvad gik godt eller galt? (open coding)
    gennemgaaet         timestamptz               -- sat, når du har gemt en vurdering
);

-- Pooling: de bedste træf fra flere søgemetoder samlet, så facit bliver (næsten) komplet.
-- Hver sag får en grad:  2 = kernesag (løser samme problem)  1 = nær variant eller delvis løsning  0 = ikke relevant
-- Kernesagerne bliver relevant_doc_ids i datasættet; 1 og 2 står i relevance_grades.
create table if not exists kandidat_pool (
    kandidat_id  text not null references kandidater(id) on delete cascade,
    sagsid       text not null,
    vektor_rang  int,          -- plads i vektorsøgning på spørgsmålet (bge-m3), hvis i top 5
    ord_rang     int,          -- plads i ordsøgning (Postgres fuldtekst), hvis i top 5
    model_rang   int,          -- bedste plads i modellens egne søgninger, hvis i top 5
    grad         smallint check (grad between 0 and 2),  -- dit mærke. null = ikke mærket endnu
    maerket      timestamptz,
    primary key (kandidat_id, sagsid)
);

-- Claudes forslag (Claude Cowork, se evals/claude/prompt.md). Ligger adskilt fra dine egne mærker,
-- så vi kan måle, hvor ofte du er enig med Claude. Indlæses med evals/importer_claude.py
alter table kandidater add column if not exists claude_behavior   text;         -- answer | refuse | clarify
alter table kandidater add column if not exists claude_note       text;         -- fx et hul i videnbasen
alter table kandidater add column if not exists claude_importeret timestamptz;
alter table kandidater add column if not exists behavior          text;         -- dit valg, når ingen sag løser det: refuse | clarify
alter table kandidat_pool add column if not exists grad               smallint check (grad between 0 and 2);
alter table kandidat_pool add column if not exists claude_grad        smallint;  -- Claudes forslag 0-2. null = Claude har ikke set den
alter table kandidat_pool add column if not exists claude_rang        int;      -- Claudes rækkefølge (1 = mest brugbar)
alter table kandidat_pool add column if not exists claude_begrundelse text;

---------------------------------------------------------------------------------------------------
-- HYBRID SEARCH OG RERANKER
-- Ordsøgning: Postgres' indbyggede fuldtekstsøgning med dansk ordstamme ("printeren" og "printer" bliver ens).
-- fts udregnes automatisk af Postgres, når en række indsættes (generated column), og GIN-indekset gør den hurtig.
---------------------------------------------------------------------------------------------------
alter table helpdesk_sager add column if not exists fts tsvector
    generated always as (to_tsvector('danish', coalesce(emne, '') || ' ' || content)) stored;
create index if not exists helpdesk_sager_fts_idx on helpdesk_sager using gin (fts);
alter table iso_procedure add column if not exists fts tsvector
    generated always as (to_tsvector('danish', coalesce(overskrift, '') || ' ' || content)) stored;
create index if not exists iso_procedure_fts_idx on iso_procedure using gin (fts);

-- Hvilken søgning et spørgsmål brugte
alter table traces add column if not exists soegemetode text;   -- vektor | hybrid
alter table traces add column if not exists reranker    text;   -- null = ingen, ellers modellens navn

alter table soegninger add column if not exists soegemetode     text;
alter table soegninger add column if not exists reranker        text;
alter table soegninger add column if not exists hentet          int;               -- kandidater hentet før fusion/reranking
alter table soegninger add column if not exists ms_rerank       int;
alter table soegninger add column if not exists rerank_pris_usd double precision;

-- Hvert træf kan nu vise, hvordan det kom frem. Alle kandidater logges; kun rang <= soegninger.antal gik til modellen
alter table soege_traef add column if not exists vektor_rang  int;               -- plads i vektorsøgningen
alter table soege_traef add column if not exists ord_rang     int;               -- plads i ordsøgningen (kun hybrid)
alter table soege_traef add column if not exists rrf_score    double precision;  -- sum af 1/(60 + plads) (kun hybrid)
alter table soege_traef add column if not exists foer_rang    int;               -- plads før reranking
alter table soege_traef add column if not exists rerank_score double precision;  -- rerankerens score 0-1

-- Søgninger fra en eval-kørsel (evals/koer_soegning.py) har intet trace, men peger på kørslen og testcasen
alter table soegninger add column if not exists eval_koersel_id int references eval_koersler(id) on delete cascade;
alter table soegninger add column if not exists testcase_id     text;
create index if not exists soegninger_eval_idx on soegninger (eval_koersel_id, testcase_id);

-- Spørgsmålets side (dev | test) ligger fast, når den først er valgt, så intet flytter sig mellem to versioner
alter table kandidater add column if not exists split text;
