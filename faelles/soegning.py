"""Søgning med valgfri hybrid search og reranker. Bruges af MCP-serveren (og senere eval-kørslerne).

Pipeline:
    spørgsmål -> [vektor | hybrid] henter HENT kandidater -> [ingen | reranker] sorterer -> de 'antal' bedste

    vektor   bge-m3 + pgvector, cosinus-afstand (det, systemet altid har brugt)
    hybrid   vektorsøgning OG ordsøgning (Postgres fuldtekst, dansk ordstamme) smeltet sammen med RRF:
             hver sag får 1/(60 + plads) fra hver liste, og tallene lægges sammen. RRF bruger kun pladserne,
             så det gør ikke noget, at en vektorafstand og en ordscore ikke kan sammenlignes.
    reranker en model, der læser spørgsmålet og hver kandidat SAMMEN og giver en score for, hvor godt de passer
             (en "cross-encoder"). Mere præcis end vektorsøgning, men for langsom til at læse alle sager, så den
             får kun kandidaterne fra første trin.
"""

import re
import time

import httpx

from faelles.db import forbind
from faelles.konfiguration import hemmeligheder
from faelles.llm import OPENROUTER_URL, embed

METODER = ("vektor", "hybrid")
STANDARD_METODE = "vektor"
# Navn i brugerfladen -> modellen hos OpenRouter. BGE Reranker v2 M3 (som på arbejdet) findes ikke på OpenRouter;
# Qwen3 Reranker 0.6B er den nærmeste: åben model i næsten samme størrelse og flersproget.
RERANKERE = {"qwen3-reranker-0.6b": "qwen/qwen3-reranker-0.6b"}
HENT = 20       # kandidater fra første trin
RRF_K = 60      # standardværdien fra den oprindelige RRF-artikel (Cormack m.fl., 2009)

# Pr. tabel: kolonnerne, der returneres (indholdet sidst), og teksten, rerankeren skal læse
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


def ord_forespoergsel(spoergsmaal):
    """Ordene som en ELLER-forespørgsel til to_tsquery: 'printer | virker | ikke'.

    ELLER, fordi et spørgsmål sjældent har alle ord til fælles med en sag. ts_rank giver alligevel flest point
    til sager med flest (og sjældne) ord. Små ord og fyldord fjernes af den danske ordliste i Postgres.
    """
    ord_ = sorted({o for o in re.findall(r"\w{3,}", spoergsmaal.lower()) if not o.isdigit() or len(o) > 3})
    return " | ".join(ord_)


def _vektor(cur, tabel, embedding, n):
    cur.execute(
        f"select id from {tabel} order by embedding <=> %s::vector limit %s",
        (embedding, n),
    )
    return [r[0] for r in cur.fetchall()]


def _ord(cur, tabel, spoergsmaal, n):
    forespoergsel = ord_forespoergsel(spoergsmaal)
    if not forespoergsel:
        return []
    cur.execute(
        f"select id from {tabel}, to_tsquery('danish', %s) q where fts @@ q "
        "order by ts_rank(fts, q) desc, id limit %s",
        (forespoergsel, n),
    )
    return [r[0] for r in cur.fetchall()]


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
    con = forbind()
    try:
        with con.cursor() as cur:
            vektor_ids = _vektor(cur, tabel, embedding, hent)
            ord_ids = _ord(cur, tabel, spoergsmaal, hent) if metode == "hybrid" else []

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

            # Hent rækkerne og deres vektorafstand (også for sager, kun ordsøgningen fandt)
            cur.execute(
                f"select id, {opsaetning['kolonner']}, embedding <=> %s::vector from {tabel} where id = any(%s)",
                (embedding, ids),
            )
            efter_id = {r[0]: r[1:] for r in cur.fetchall()}
    finally:
        con.close()
    maalinger["ms_db"] = round((time.perf_counter() - start) * 1000)

    kandidater = [
        {
            "raekke": efter_id[i],
            "afstand": float(efter_id[i][-1]),
            "vektor_rang": vektor_rang.get(i),
            "ord_rang": ord_rang.get(i),
            "rrf_score": round(rrf[i], 5) if i in rrf else None,
            "foer_rang": nr,
            "rerank_score": None,
        }
        for nr, i in enumerate(ids, start=1)
    ]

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
