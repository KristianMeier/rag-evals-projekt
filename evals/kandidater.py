"""Trin 3: Kandidater til det første golden dataset (help desk).

Hvad scriptet gør:
    1. Vælger kandidatspørgsmål blandt de FRASORTEREDE help desk-sager (de ligger ikke i indekset, så et
       spørgsmål kan ikke bare finde sig selv). Lige mange fra hver kategori, så små kategorier også kommer med.
    2. Sender hvert spørgsmål gennem det rigtige system (backenden) som kilde "gennemgang". Hvert svar bliver
       et trace i loggen.
    3. Pooling: samler de 5 bedste træf fra tre søgemetoder, så facit bliver (næsten) komplet:
           vektor  bge-m3 på spørgsmålet, som det står
           ord     ordsøgning med BM25 (finder fx "PRT01" og "MI-2026-031" eksakt)
           model   modellens egne søgninger (den omformulerer spørgsmålet)
    4. Gemmer det hele i tabellerne kandidater og kandidat_pool. Gennemgangen sker på siden "Gennemgang".

Kør (backenden skal køre):
    docker compose run --rm app python -m evals.kandidater                # 60 kandidater
    docker compose run --rm app python -m evals.kandidater --antal 30
    docker compose run --rm app python -m evals.kandidater --forfra       # nye kandidater; stopper, hvis du har mærket noget
    docker compose run --rm app python -m evals.kandidater --kun-fejlede  # spørg igen, hvor svaret fejlede
"""

import argparse
import csv
import os
import random
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx

from faelles import llm, soegning
from faelles.db import forbind
from faelles.logning import logning
from indlaesning.help_desk.indlaes import MIN_ORD, SAGER, TOM_BESKRIVELSE, normaliser, rens, sorter

BACKEND_URL = os.environ.get("BACKEND_URL", "http://app:7865")  # containeren app i docker compose
TABEL = "helpdesk_sager"
POOL_DYBDE = 5   # top 5 fra hver søgemetode
SAMTIDIGE = 4    # spørgsmål, der sendes til backenden på samme tid
SEED = 42        # samme kandidater hver gang


def laes_sager():
    sager = []
    for fil in sorted(SAGER.glob("*.csv")):
        with fil.open(encoding="utf-8-sig", newline="") as f:
            sager += list(csv.DictReader(f, delimiter=";"))
    return sager


def spoergsmaal_fra(sag):
    """Det, en supporter ville skrive: den rensede beskrivelse. Er den tom eller 'se emne', bruges emnet."""
    problem = rens(sag["Beskrivelse"])
    if TOM_BESKRIVELSE.fullmatch(normaliser(problem)) or len(normaliser(problem).split()) < MIN_ORD:
        problem = sag["Emne"]
    return problem.strip()


def vaelg(antal):
    """Lige mange frasorterede sager fra hver kategori. Dubletter springes over (deres tekst ER i indekset)."""
    sager = laes_sager()
    efter_id = {s["SagsID"]: s for s in sager}
    _, frasorterede = sorter(sager)
    pr_kategori = defaultdict(list)
    for f in frasorterede:
        if f["Årsag"].startswith("Dublet") or f["Årsag"].startswith("Tom beskrivelse"):
            continue
        pr_kategori[f["Kategori"]].append(f)
    rng = random.Random(SEED)
    for liste in pr_kategori.values():
        rng.shuffle(liste)

    valgte, sete = [], set()
    while len(valgte) < antal and any(pr_kategori.values()):
        for kategori in sorted(pr_kategori):  # én fra hver kategori ad gangen
            while pr_kategori[kategori] and len(valgte) < antal:
                f = pr_kategori[kategori].pop()
                sag = efter_id[f["SagsID"]]
                tekst = spoergsmaal_fra(sag)
                if normaliser(tekst) in sete:  # samme spørgsmål to gange giver ingen ny viden
                    continue
                sete.add(normaliser(tekst))
                original = " | ".join(x for x in (sag["Løsning"].strip(), sag["Beskedtekst"].strip()) if x)
                valgte.append({
                    "kilde_sagsid": sag["SagsID"], "kategori": sag["Kategori"], "emne": sag["Emne"],
                    "frasorteret_aarsag": f["Årsag"], "spoergsmaal": tekst, "original_loesning": original,
                })
                break
    return valgte


def spoerg_systemet(kandidat_id, spoergsmaal):
    """Sender spørgsmålet til backenden som kilde 'gennemgang'. Returnerer trace-id'et (også ved fejl)."""
    try:
        svar = httpx.post(
            f"{BACKEND_URL}/api/spoerg",
            json={"spoergsmaal": spoergsmaal, "tilstand": "help_desk", "kilde": "gennemgang",
                  "testcase_id": kandidat_id},
            timeout=600,
        )
        return svar.json().get("id")
    except Exception as fejl:
        logning(f"  {kandidat_id}: kunne ikke spørge systemet: {fejl!r}")
        return None


def byg_pool(con, kandidat_id, spoergsmaal, trace_id):
    """De bedste træf fra tre metoder samlet. Hver sag får sin plads i de metoder, der fandt den."""
    pool = defaultdict(dict)
    sagsid_for = dict(con.execute(f"select id, sagsid from {TABEL}"))
    fundet = soegning.vektorsoegning(con, TABEL, llm.embed([spoergsmaal])[0])[:POOL_DYBDE]
    for rang, (i, _afstand) in enumerate(fundet, start=1):
        pool[sagsid_for[i]]["vektor_rang"] = rang
    for rang, i in enumerate(soegning.ordsoegning(con, TABEL, spoergsmaal, POOL_DYBDE), start=1):
        pool[sagsid_for[i]]["ord_rang"] = rang
    if trace_id:
        for sagsid, rang in con.execute(
            "select t.kilde, min(t.rang) from soegninger s join soege_traef t on t.soegning_id = s.id "
            "where s.trace_id = ? and s.vaerktoej = 'soeg_helpdesk_sager' and t.rang <= ? group by t.kilde",
            (trace_id, POOL_DYBDE),
        ).fetchall():
            pool[sagsid]["model_rang"] = rang
    for sagsid, rang in pool.items():
        con.execute(
            "insert into kandidat_pool (kandidat_id, sagsid, vektor_rang, ord_rang, model_rang) "
            "values (?, ?, ?, ?, ?) on conflict (kandidat_id, sagsid) do update set "
            # Ved genkørsel: behold din mærkning, opdatér kun placeringerne
            "vektor_rang = excluded.vektor_rang, ord_rang = excluded.ord_rang, model_rang = excluded.model_rang",
            (kandidat_id, sagsid, rang.get("vektor_rang"), rang.get("ord_rang"), rang.get("model_rang")),
        )
    return len(pool)


def koer_fejlede_igen(con):
    """Spørger systemet igen for kandidater, hvis svar fejlede, og opdaterer modellens del af poolen.
    Din vurdering og mærkning bevares."""
    with con:
        fejlede = con.execute(
            "select k.id, k.spoergsmaal from kandidater k left join traces t on t.id = k.trace_id "
            "where t.status is distinct from 'ok' order by k.id"
        ).fetchall()
    logning(f"{len(fejlede)} kandidater uden gyldigt svar. Spørger igen ({SAMTIDIGE} ad gangen) ...")
    with ThreadPoolExecutor(SAMTIDIGE) as pulje:
        trace_ids = list(pulje.map(lambda r: spoerg_systemet(r[0], r[1]), fejlede))
    for (kandidat_id, spoergsmaal), trace_id in zip(fejlede, trace_ids):
        with con:  # én transaktion pr. kandidat, så databasen ikke er låst længe
            con.execute("update kandidater set trace_id = ? where id = ?", (trace_id, kandidat_id))
            byg_pool(con, kandidat_id, spoergsmaal, trace_id)
            status = (con.execute("select status from traces where id = ?", (trace_id,)).fetchone() or ["intet svar"])[0]
            logning(f"  {kandidat_id}: {status}")


def arkiver_svar():
    """Flytter Claudes gamle svarfiler væk. kand-001 bliver et nyt spørgsmål, men importen matcher kun på id, så
    ellers ville de gamle svar lydløst blive lagt på de nye spørgsmål."""
    mappe = Path(__file__).resolve().parent / "claude"
    svar = sorted(mappe.glob("svar*.jsonl"))
    if svar:
        arkiv = mappe / "arkiv" / time.strftime("%Y%m%d-%H%M%S")
        arkiv.mkdir(parents=True)
        for fil in svar:
            fil.rename(arkiv / fil.name)
        logning(f"{len(svar)} gamle svarfiler flyttet til evals/claude/arkiv/{arkiv.name}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--antal", type=int, default=60)
    parser.add_argument("--forfra", action="store_true", help="Slet tidligere kandidater og al mærkning af dem")
    parser.add_argument("--slet-mine-maerker", action="store_true", help="Sammen med --forfra: slet også dine egne mærker")
    parser.add_argument("--kun-fejlede", action="store_true",
                        help="Spørg kun igen for kandidater, hvis svar fejlede. Mærkningen bevares")
    args = parser.parse_args()
    start = time.time()

    con = forbind()
    if args.kun_fejlede:
        try:
            koer_fejlede_igen(con)
        finally:
            con.close()
        logning(f"Færdig på {time.time() - start:.0f} sek.")
        return
    try:
        with con:
            findes = con.execute("select count(*) from kandidater").fetchone()[0]
            if findes and not args.forfra:
                raise SystemExit(f"Der er allerede {findes} kandidater. Brug --forfra for at slette dem og starte igen.")
            mine = con.execute("select (select count(*) from kandidat_pool where grad is not null) + (select count(*) "
                               "from kandidater where vurdering is not null or note is not null or behavior is not null)"
                               ).fetchone()[0]
            if mine and not args.slet_mine_maerker:
                raise SystemExit(f"Du har sat {mine} mærker og noter, som ville blive slettet. De ligger kun i databasen. "
                                 "Er du sikker, så tilføj --slet-mine-maerker.")
            arkiver_svar()
            con.execute("delete from kandidater")

        valgte = vaelg(args.antal)
        for nr, k in enumerate(valgte, start=1):
            k["id"] = f"kand-{nr:03d}"
        logning(f"{len(valgte)} kandidater valgt fra {len({k['kategori'] for k in valgte})} kategorier. "
                f"Sender dem til systemet ({SAMTIDIGE} ad gangen) ...")

        with ThreadPoolExecutor(SAMTIDIGE) as pulje:
            trace_ids = list(pulje.map(lambda k: spoerg_systemet(k["id"], k["spoergsmaal"]), valgte))

        for k, trace_id in zip(valgte, trace_ids):
            with con:  # én transaktion pr. kandidat, så databasen ikke er låst længe
                con.execute(
                    "insert into kandidater (id, kilde_sagsid, kategori, emne, frasorteret_aarsag, spoergsmaal, "
                    "original_loesning, trace_id) values (?, ?, ?, ?, ?, ?, ?, ?)",
                    (k["id"], k["kilde_sagsid"], k["kategori"], k["emne"], k["frasorteret_aarsag"],
                     k["spoergsmaal"], k["original_loesning"], trace_id),
                )
                antal_i_pool = byg_pool(con, k["id"], k["spoergsmaal"], trace_id)
                logning(f"  {k['id']} {k['kategori']:<22} pool {antal_i_pool:>2} sager | {k['spoergsmaal'][:60]}")
    finally:
        con.close()
    from evals.claude_filer import skriv_spoergsmaal
    skriv_spoergsmaal()  # evals/claude/de-60-spoergsmaal.csv til Claude Cowork
    logning(f"Færdig på {time.time() - start:.0f} sek. Gennemgå kandidaterne på http://localhost:7864/gennemgang")


if __name__ == "__main__":
    main()
