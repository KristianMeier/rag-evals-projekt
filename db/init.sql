-- Køres automatisk af Postgres-containeren første gang (tom database).
-- Opretter pgvector og de to tabeller. Indlæsningerne fylder dem (se README, "Kør i Docker").

create extension if not exists vector;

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
