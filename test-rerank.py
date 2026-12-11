"""Test af BGE Reranker v2 M3 på vLLM.

Den normale søgning (bge-m3) henter 20 afsnit fra ISO 42001-tabellen. Rerankeren sorterer dem igen, og testen
viser, hvilke afsnit der ville ligge i top 5 før og efter. Alt foregår internt (srvllm og databasen).

Kør i en [dst_assistant]-session fra projektmappen:
    uv run python test-rerank.py
    uv run python test-rerank.py --url https://srvllm.dst.local/v1 --model BAAI/bge-reranker-v2-m3
    uv run python test-rerank.py "Mit eget spørgsmål"
"""
import argparse
import os
import ssl
import time
from pathlib import Path

import httpx

from mcp_server import soeg_iso

STANDARD_SPOERGSMAAL = [
    "Hvem skal godkende et nyt AI-system?",  # gik galt 10-12-2026: AIMS-05-01 kom ikke med i top 5
    "Må jeg bruge ChatGPT til fortrolige data?",
    "Hvad gør jeg, hvis en AI-model begynder at give forkerte resultater?",
]

parser = argparse.ArgumentParser()
parser.add_argument("spoergsmaal", nargs="*", help="Egne spørgsmål. Ellers bruges tre standardspørgsmål")
parser.add_argument("--url", default="https://srvllm.dst.local/v1", help="vLLM-adressen, hvor rerankeren kører")
parser.add_argument("--model", help="Rerankerens navn. Ellers vælges den første model med 'rerank' i navnet")
parser.add_argument("--hent", type=int, default=20, help="Hvor mange afsnit søgningen henter til rerankeren")
parser.add_argument("--top", type=int, default=5, help="Hvor mange afsnit modellen ville få (i dag 5)")
args = parser.parse_args()
url = args.url.rstrip("/")

http = httpx.Client(
    verify=ssl.create_default_context(),  # Windows' certifikatlager
    timeout=120,
    headers={"Authorization": f"Bearer {os.environ['SRVLLM_API_KEY']}"},
)

# 1. Hvilke modeller svarer på adressen?
svar = http.get(f"{url}/models")
if svar.status_code != 200:
    raise SystemExit(f"{url}/models svarede {svar.status_code}: {svar.text[:300]}")
modeller = [m["id"] for m in svar.json().get("data", [])]
print(f"Modeller på {url}: {modeller}")
model = args.model or next((m for m in modeller if "rerank" in m.lower()), None)
if not model:
    raise SystemExit(
        "Ingen reranker på denne adresse. Find den på srvllm1 med\n"
        "    ps -o pid,args -C python3 | grep -i rerank\n"
        "og se efter --port og --served-model-name. Spørg den, der driver srvllm, hvilken sti proxyen bruger, "
        "og kør igen med --url og --model."
    )
print(f"Reranker: {model}")


def kort(filnavn, overskrift):
    sidste = (overskrift or "").split(" > ")[-1]
    return f"{Path(filnavn).stem[:40]} – {sidste[:45]}"


for spoergsmaal in args.spoergsmaal or STANDARD_SPOERGSMAAL:
    # 2. Den normale søgning, bare med flere afsnit end de 5, modellen får i dag
    kandidater, maalinger = soeg_iso.retrieve_chunks(spoergsmaal, args.hent)
    chunks = [k["raekke"] for k in kandidater]
    dokumenter = [f"{filnavn} – {overskrift}\n{content}" for filnavn, overskrift, content, _ in chunks]

    # 3. Rerankeren giver hvert afsnit en score for, hvor godt det svarer på spørgsmålet
    start = time.time()
    svar = http.post(f"{url}/rerank", json={"model": model, "query": spoergsmaal, "documents": dokumenter})
    ms_rerank = round((time.time() - start) * 1000)
    print(f"\n===== {spoergsmaal}")
    if svar.status_code != 200:
        print(f"FEJL fra /rerank ({svar.status_code}): {svar.text[:500]}")
        continue
    resultater = sorted(svar.json()["results"], key=lambda r: -r["relevance_score"])
    print(f"Søgning {maalinger['ms_embed'] + maalinger['ms_db']} ms, rerank af {len(dokumenter)} afsnit {ms_rerank} ms")
    print(f"{'Ny':>3} {'Før':>4} {'Score':>7} {'Afstand':>8}  Afsnit")
    for ny, resultat in enumerate(resultater, start=1):
        foer = resultat["index"] + 1
        filnavn, overskrift, _, afstand = chunks[resultat["index"]]
        flyt = "↑" if ny <= args.top < foer else ("↓" if foer <= args.top < ny else " ")
        print(f"{ny:>3} {foer:>4} {resultat['relevance_score']:>7.3f} {float(afstand):>8.3f} {flyt} {kort(filnavn, overskrift)}")
        if ny == args.top:
            print(f"    {'-' * 70} (modellen får kun afsnit over denne linje)")
