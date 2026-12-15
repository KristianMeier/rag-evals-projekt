"""Søgning i Azure AI Search. Bruges af faelles/soegning.py, når settings.py har "soegning": "azure".

For at sammenligningen med den lokale søgning er fair, skifter KUN søgemotoren:
    - samme rækker og samme bge-m3-vektorer: de kopieres fra SQLite (indlaesning/azure_search.py)
    - samme antal kandidater (20) og samme reranker bagefter (i soegning.py)
    - BM25 med analyzeren da.lucene: danske ordstammer og fyldord som Snowball, ligesom den lokale ordsøgning
    - "exhaustive": vektoren sammenlignes med ALLE rækker, ligesom lokalt (ellers bruger Azure et hurtigt, omtrentligt
      HNSW-indeks, som kan overse noget)
    - hybrid: Azure smelter selv vektor- og ordlisten sammen med RRF. Som standard tager Azure 50 ordtræf med; det
      sættes til 20 som lokalt med maxTextRecallSize, der kun findes i preview-API'et

Login: rollerne "Search Index Data Contributor" (læse og skrive dokumenter) og "Search Service Contributor" (oprette
indekset), og ingen API-nøgler. DefaultAzureCredential finder "az login" lokalt og en managed identity i Azure.
"""

import os
import re
import time

import httpx
import numpy as np

API = "2026-04-01"                 # nyeste stabile version
API_HYBRID = "2026-08-01-preview"  # kun til maxTextRecallSize
DIMENSIONER = 1024                 # bge-m3

# Pr. SQLite-tabel: indeksets navn og felterne. "soeg" = med i BM25 (svarer til FTS-tabellen lokalt: emne/overskrift
# og indhold). Felternes rækkefølge er den samme som kolonnerne i soegning.TABELLER
INDEKS = {
    "helpdesk_sager": {
        "navn": "helpdesk-sager",
        "felter": {"sagsid": "Edm.String", "kategori": "Edm.String", "emne": "Edm.String", "content": "Edm.String"},
        "soeg": ("emne", "content"),
    },
    "iso_procedure": {
        "navn": "iso-procedure",
        "felter": {"filnavn": "Edm.String", "overskrift": "Edm.String", "content": "Edm.String"},
        "soeg": ("overskrift", "content"),
    },
}

_token = {"vaerdi": None, "udloeber": 0}
_login = None


def _url(sti, api=API):
    navn = os.environ.get("AZURE_SEARCH_NAVN")
    if not navn:
        raise SystemExit("AZURE_SEARCH_NAVN mangler i .env. Det er navnet på søgetjenesten, fx srch-rag-projekt-km01.")
    return f"https://{navn}.search.windows.net{sti}{'&' if '?' in sti else '?'}api-version={api}"


def _headers():
    """Et token til søgetjenesten. Det genbruges, til der er 5 minutter tilbage (et nyt fra az login tager 1-3 sek.)"""
    global _login
    if time.time() > _token["udloeber"] - 300:
        from azure.identity import DefaultAzureCredential

        _login = _login or DefaultAzureCredential(process_timeout=60)
        token = _login.get_token("https://search.azure.com/.default")
        _token.update(vaerdi=token.token, udloeber=token.expires_on)
    return {"Authorization": f"Bearer {_token['vaerdi']}"}


def _kald(metode, sti, api=API, **kwargs):
    svar = httpx.request(metode, _url(sti, api), headers=_headers(), timeout=60, **kwargs)
    if svar.status_code == 403:
        raise SystemExit("Ingen adgang til søgetjenesten. Dit login skal have rollerne 'Search Index Data Contributor' "
                         "og 'Search Service Contributor' (Access control (IAM)), og Keys skal tillade roller.")
    if svar.is_error:
        raise RuntimeError(f"Azure AI Search svarede {svar.status_code}: {svar.text[:500]}")
    return svar


def opret_indeks(tabel):
    """Sletter og opretter indekset forfra, så det altid passer med tabellen i SQLite."""
    opsaetning = INDEKS[tabel]
    felter = [{"name": "id", "type": "Edm.String", "key": True}]  # rækkens id i SQLite
    for navn, type_ in opsaetning["felter"].items():
        soeg = navn in opsaetning["soeg"]
        felter.append({"name": navn, "type": type_, "searchable": soeg, "filterable": not soeg,
                       **({"analyzer": "da.lucene"} if soeg else {})})
    felter.append({
        "name": "embedding", "type": "Collection(Edm.Single)", "searchable": True, "retrievable": True,
        "dimensions": DIMENSIONER, "vectorSearchProfile": "cosinus",
    })
    _kald("DELETE", f"/indexes/{opsaetning['navn']}") if _findes(opsaetning["navn"]) else None
    _kald("PUT", f"/indexes/{opsaetning['navn']}", json={
        "name": opsaetning["navn"],
        "fields": felter,
        "vectorSearch": {
            # HNSW skal angives, selv om søgningen bruger "exhaustive" (alle rækker)
            "algorithms": [{"name": "hnsw", "kind": "hnsw", "hnswParameters": {"metric": "cosine"}}],
            "profiles": [{"name": "cosinus", "algorithm": "hnsw"}],
        },
    })


def _findes(indeks):
    return httpx.get(_url(f"/indexes/{indeks}"), headers=_headers(), timeout=60).status_code == 200


def upload(tabel, dokumenter):
    """dokumenter: dicts med id, felterne og embedding. Sendes 100 ad gangen."""
    indeks = INDEKS[tabel]["navn"]
    for i in range(0, len(dokumenter), 100):
        svar = _kald("POST", f"/indexes/{indeks}/docs/index",
                     json={"value": [{"@search.action": "upload", **d} for d in dokumenter[i : i + 100]]})
        fejl = [r for r in svar.json()["value"] if not r["status"]]
        if fejl:
            raise RuntimeError(f"{len(fejl)} dokumenter blev ikke gemt i {indeks}: {fejl[:3]}")


def antal(tabel):
    return int(_kald("GET", f"/indexes/{INDEKS[tabel]['navn']}/docs/$count").text.lstrip("\ufeff"))


def soeg(tabel, spoergsmaal, embedding, metode, hent):
    """Returnerer [(række uden id, afstand, rrf-score eller None)] i Azures rækkefølge.

    Afstanden regnes her ud fra rækkens egen vektor, så den er den samme cosinus-afstand som lokalt. Azures egen
    score er en omregning af cosinus, og i hybrid er den RRF-summen.
    """
    opsaetning = INDEKS[tabel]
    felter = list(opsaetning["felter"])
    krop = {
        "select": ",".join([*felter, "embedding"]),
        "top": hent,
        "vectorQueries": [{"kind": "vector", "vector": embedding, "fields": "embedding", "k": hent, "exhaustive": True}],
    }
    api = API
    if metode == "hybrid":
        # Samme ord som den lokale ordsøgning: kun bogstaver og tal, kombineret med ELLER ("any")
        krop.update(search=" ".join(re.findall(r"\w+", spoergsmaal)) or "*", searchMode="any",
                    searchFields=",".join(opsaetning["soeg"]), hybridSearch={"maxTextRecallSize": hent})
        api = API_HYBRID
    resultater = _kald("POST", f"/indexes/{opsaetning['navn']}/docs/search", api=api, json=krop).json()["value"]

    v = np.asarray(embedding, dtype=np.float32)
    ud = []
    for r in resultater:
        d = np.asarray(r["embedding"], dtype=np.float32)
        afstand = float(1 - d @ v / (np.linalg.norm(d) * np.linalg.norm(v)))
        ud.append((tuple(r[f] for f in felter), afstand, r["@search.score"] if metode == "hybrid" else None))
    return ud
