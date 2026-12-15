"""Søgning med valgfri hybrid search og reranker. Bruges af MCP-serveren (og senere eval-kørslerne).

Pipeline:
    spørgsmål -> [vektor | hybrid] henter HENT kandidater -> [ingen | reranker] sorterer -> de 'antal' bedste

    vektor   bge-m3, cosinus-afstand (det, systemet altid har brugt)
    hybrid   vektorsøgning OG ordsøgning (SQLite FTS5 med BM25, dansk ordstamme) smeltet sammen med RRF:
             hver sag får 1/(60 + plads) fra hver liste, og tallene lægges sammen. RRF bruger kun pladserne,
             så det gør ikke noget, at en vektorafstand og en ordscore ikke kan sammenlignes.
    reranker en model, der læser spørgsmålet og hver kandidat SAMMEN og giver en score for, hvor godt de passer
             (en "cross-encoder"). Mere præcis end vektorsøgning, men for langsom til at læse alle sager, så den
             får kun kandidaterne fra første trin.
"""

import re
import time

import httpx
import numpy as np
import snowballstemmer

from faelles.db import forbind, til_json
from faelles.konfiguration import hemmeligheder
from faelles.llm import OPENROUTER_URL, embed
from settings import BACKEND

METODER = ("vektor", "hybrid")
STANDARD_METODE = "vektor"
# Navn i brugerfladen -> modellen hos OpenRouter. BGE Reranker v2 M3 (som på arbejdet) findes ikke på OpenRouter;
# Qwen3 Reranker 0.6B er den nærmeste: åben model i næsten samme størrelse og flersproget.
RERANKERE = {"qwen3-reranker-0.6b": "qwen/qwen3-reranker-0.6b"}
HENT = 20       # kandidater fra første trin
RRF_K = 60      # standardværdien fra den oprindelige RRF-artikel (Cormack m.fl., 2009)

# Pr. tabel: kolonnerne, der returneres (indholdet sidst), og teksten, rerankeren skal læse
# Databasen er lille (under 2.000 rækker), så vektorsøgningen sammenligner bare med alle rækker. Det er præcist, i
# modsætning til et vektorindeks (fx hnsw i pgvector), som er hurtigere på millioner af rækker, men kan overse noget
TABELLER = {
    "helpdesk_sager": {
        "kolonner": "sagsid, kategori, emne, content",
        "rerank_tekst": lambda r: f"{r[2]}\n{r[3]}",
    },
    "iso_procedure": {
        "kolonner": "filnavn, overskrift, content",
        "rerank_tekst": lambda r: f"{r[1] or ''}\n{r[2]}",
    },
}


STEMMER = snowballstemmer.stemmer("danish")
# Ord, der står i næsten alle tekster og ikke siger noget om emnet (listen fra Snowball, den samme som Postgres bruger)
FYLDORD = set(
    "og i jeg det at en den til er som på de med han af for ikke der var mig sig men et har om vi min havde ham hun nu "
    "over da fra du ud sin dem os op man hans hvor eller hvad skal selv her alle vil blev kunne ind når være dog noget "
    "ville jo deres efter ned skulle denne end dette mit også under have dig anden hende mine alt meget sit sine vor mod "
    "disse hvis din nogle hos blive mange ad bliver hendes været thi jer sådan".split()
)


def ordstammer(tekst):
    """Teksten som danske ordstammer uden fyldord: "Printeren virker ikke" -> ["print", "virk"]."""
    return STEMMER.stemWords([o for o in re.findall(r"\w+", tekst.lower()) if o not in FYLDORD])


def til_blob(vektor):
    """Vektoren som bytes (float32) til kolonnen embedding."""
    return np.asarray(vektor, dtype=np.float32).tobytes()


def gem_raekker(con, tabel, kolonner, raekker, kun=None):
    """Erstatter hele tabellen og dens ordindeks, eller kun rækkerne, hvor første kolonne er i listen kun.

    raekker: (værdier i samme rækkefølge som kolonner, vektor).

    Kaldes inde i en transaktion, så de gamle data bevares, hvis noget fejler. Den sidste kolonne er indholdet og den
    næstsidste overskriften/emnet; de to kan findes med ordsøgning.
    """
    hvor = "" if kun is None else f" where {kolonner[0]} in (select value from json_each(?))"
    valgte = () if kun is None else (til_json(list(kun)),)
    con.execute(f"delete from {tabel}_ord" + (f" where rowid in (select id from {tabel}{hvor})" if hvor else ""), valgte)
    con.execute(f"delete from {tabel}{hvor}", valgte)
    for vaerdier, vektor in raekker:
        ny = con.execute(
            f"insert into {tabel} ({', '.join(kolonner)}, embedding) values ({', '.join('?' * len(kolonner))}, ?)",
            (*vaerdier, til_blob(vektor)),
        )
        con.execute(f"insert into {tabel}_ord (rowid, tekst) values (?, ?)",
                    (ny.lastrowid, " ".join(ordstammer(f"{vaerdier[-2] or ''} {vaerdier[-1]}"))))


def vektorsoegning(con, tabel, embedding):
    """Alle rækker som [(id, cosinus-afstand)], nærmeste først. 0 = ens, 1 = intet til fælles."""
    raekker = con.execute(f"select id, embedding from {tabel}").fetchall()
    if not raekker:
        return []
    matrix = np.frombuffer(b"".join(r[1] for r in raekker), dtype=np.float32).reshape(len(raekker), -1)
    v = np.asarray(embedding, dtype=np.float32)
    afstand = 1 - matrix @ v / (np.linalg.norm(matrix, axis=1) * np.linalg.norm(v))
    return [(raekker[i][0], float(afstand[i])) for i in np.argsort(afstand, kind="stable")]


def ordsoegning(con, tabel, spoergsmaal, n):
    """Id'erne på de n bedste rækker efter BM25.

    Ordene kombineres med ELLER, fordi et spørgsmål sjældent har alle ord til fælles med en sag. BM25 giver alligevel
    flest point til sager med flest fælles ord, og sjældne ord tæller mest.
    """
    ord_ = sorted(set(ordstammer(spoergsmaal)))
    if not ord_:
        return []
    return [r[0] for r in con.execute(
        f"select rowid from {tabel}_ord where {tabel}_ord match ? order by rank, rowid limit ?",
        (" OR ".join(f'"{o}"' for o in ord_), n),
    )]


def rerank(spoergsmaal, dokumenter, model):
    """Returnerer (scores i samme rækkefølge som dokumenterne, pris i USD)."""
    svar = httpx.post(
        f"{OPENROUTER_URL}/rerank",
        headers={"Authorization": f"Bearer {hemmeligheder.OPENROUTER_API_KEY}"},
        json={"model": model, "query": spoergsmaal, "documents": dokumenter},
        timeout=60,
    )
    svar.raise_for_status()
    data = svar.json()
    scores = [0.0] * len(dokumenter)
    for r in data["results"]:
        scores[r["index"]] = r["relevance_score"]
    return scores, (data.get("usage") or {}).get("cost")


def soeg(tabel, spoergsmaal, antal, metode=STANDARD_METODE, reranker=None, hent=HENT):
    """Returnerer (kandidater, målinger).

    kandidater: ALLE hentede kandidater i endelig rækkefølge. De første 'antal' er dem, modellen får.
        Hver er en dict: raekke (kolonnerne + afstand sidst, som de gamle søgefunktioner), afstand,
        vektor_rang, ord_rang, rrf_score, foer_rang, rerank_score.
    målinger: ms_embed, ms_db, ms_rerank, rerank_pris_usd, hentet.
    """
    if metode not in METODER:
        raise ValueError(f"Ukendt søgemetode {metode!r}. Brug en af {METODER}")
    if reranker and reranker not in RERANKERE:
        raise ValueError(f"Ukendt reranker {reranker!r}. Brug en af {list(RERANKERE)}")
    opsaetning = TABELLER[tabel]
    hent = max(hent, antal)
    maalinger = {"hentet": hent}

    start = time.perf_counter()
    embedding = embed([spoergsmaal])[0]
    maalinger["ms_embed"] = round((time.perf_counter() - start) * 1000)

    start = time.perf_counter()
    if BACKEND["soegning"] == "azure":
        # Kun søgemotoren skifter. Azure giver ikke pladserne i de to lister i hybrid, kun RRF-summen
        from faelles import azure_search

        kandidater = [
            {"raekke": (*raekke, afstand), "afstand": afstand, "vektor_rang": None, "ord_rang": None,
             "rrf_score": round(rrf, 5) if rrf is not None else None, "foer_rang": nr, "rerank_score": None}
            for nr, (raekke, afstand, rrf) in enumerate(
                azure_search.soeg(tabel, spoergsmaal, embedding, metode, hent), start=1)
        ]
        maalinger["ms_db"] = round((time.perf_counter() - start) * 1000)
        return _rerank(kandidater, maalinger, spoergsmaal, opsaetning, reranker)

    con = forbind()
    try:
        afstande = vektorsoegning(con, tabel, embedding)
        afstand = dict(afstande)
        vektor_ids = [i for i, _ in afstande[:hent]]
        ord_ids = ordsoegning(con, tabel, spoergsmaal, hent) if metode == "hybrid" else []

        vektor_rang = {i: r for r, i in enumerate(vektor_ids, start=1)}
        ord_rang = {i: r for r, i in enumerate(ord_ids, start=1)}
        if metode == "hybrid":
            rrf = {
                i: sum(1 / (RRF_K + rang[i]) for rang in (vektor_rang, ord_rang) if i in rang)
                for i in vektor_rang.keys() | ord_rang.keys()
            }
            # Højeste RRF først. Ved lige score vinder den bedste vektorplads
            ids = sorted(rrf, key=lambda i: (-rrf[i], vektor_rang.get(i, 999)))[:hent]
        else:
            rrf = {}
            ids = vektor_ids

        efter_id = {
            r[0]: (*r[1:], afstand[r[0]])
            for r in con.execute(f"select id, {opsaetning['kolonner']} from {tabel} "
                                 f"where id in ({', '.join('?' * len(ids))})", ids)
        }
    finally:
        con.close()
    maalinger["ms_db"] = round((time.perf_counter() - start) * 1000)

    kandidater = [
        {
            "raekke": efter_id[i],
            "afstand": afstand[i],
            "vektor_rang": vektor_rang.get(i),
            "ord_rang": ord_rang.get(i),
            "rrf_score": round(rrf[i], 5) if i in rrf else None,
            "foer_rang": nr,
            "rerank_score": None,
        }
        for nr, i in enumerate(ids, start=1)
    ]

    return _rerank(kandidater, maalinger, spoergsmaal, opsaetning, reranker)


def _rerank(kandidater, maalinger, spoergsmaal, opsaetning, reranker):
    """Samme reranker-trin, uanset om kandidaterne kommer fra SQLite eller Azure."""
    if reranker and kandidater:
        start = time.perf_counter()
        scores, pris = rerank(spoergsmaal, [opsaetning["rerank_tekst"](k["raekke"]) for k in kandidater],
                              RERANKERE[reranker])
        maalinger["ms_rerank"] = round((time.perf_counter() - start) * 1000)
        maalinger["rerank_pris_usd"] = pris
        for k, s in zip(kandidater, scores):
            k["rerank_score"] = round(s, 5)
        kandidater.sort(key=lambda k: -k["rerank_score"])

    return kandidater, maalinger
