"""Indlæser Claudes forslag til facit (fra Claude Cowork, se evals/claude/prompt.md).

Cowork skriver sine svar direkte som evals/claude/svar-del-1.jsonl, svar-del-2.jsonl ... Kør derefter:
    docker compose run --rm app python -m evals.importer_claude
    docker compose run --rm app python -m evals.importer_claude evals/claude/svar-del-2.jsonl   # kun én fil

Hvad der sker:
    - For hver kandidat i svaret gemmes Claudes behavior (answer/refuse) og note.
    - Claude har set alle sager, så hver sag i poolen, som Claude IKKE nævner, får claude_relevant = false.
    - Sager, Claude nævner, får claude_relevant = true med begrundelse. Er en sag ikke i poolen, tilføjes den.
    - Dine egne mærker (kolonnen relevant) røres aldrig.
    - Sagsid'er, som ikke findes i videnbasen (Claude har opfundet dem), springes over og tælles.
Scriptet kan køres igen. En ny import af samme kandidat erstatter Claudes tidligere forslag.
"""

import json
import sys
from pathlib import Path

from faelles.db import forbind
from faelles.logning import logning

MAPPE = Path(__file__).resolve().parent / "claude"


def laes_linjer(filer):
    """Tåler kodeblok-markeringer (```), tomme linjer og tekst omkring blokken."""
    svar, fejl = {}, []
    for fil in filer:
        for nr, linje in enumerate(fil.read_text(encoding="utf-8-sig").splitlines(), start=1):
            linje = linje.strip()
            if not linje.startswith("{"):
                continue
            try:
                d = json.loads(linje)
                svar[d["id"]] = d  # samme id to gange: den sidste vinder
            except (json.JSONDecodeError, KeyError) as e:
                fejl.append(f"{fil.name} linje {nr}: {e}")
    return svar, fejl


def main(filer):
    if not filer:
        raise SystemExit(f"Ingen svar-filer. Gem Claudes svar som {MAPPE}/svar-del-1.jsonl osv.")
    svar, laesefejl = laes_linjer(filer)
    logning(f"{len(svar)} svar læst fra {', '.join(f.name for f in filer)}")
    for f in laesefejl:
        logning(f"  UGYLDIG LINJE: {f}")

    con = forbind()
    try:
        with con, con.cursor() as cur:
            cur.execute("select id from kandidater")
            kandidater = {r[0] for r in cur.fetchall()}
            cur.execute("select sagsid from helpdesk_sager")
            sager = {r[0] for r in cur.fetchall()}

            opfundne, tilfoejet, relevante, refuse, advarsler = [], 0, 0, 0, []
            for kid, d in sorted(svar.items()):
                if kid not in kandidater:
                    advarsler.append(f"{kid}: findes ikke blandt kandidaterne, sprunget over")
                    continue
                behavior = d.get("behavior")
                liste = d.get("relevante") or []
                if behavior not in ("answer", "refuse"):
                    advarsler.append(f"{kid}: ukendt behavior {behavior!r}, sprunget over")
                    continue
                if behavior == "refuse" and liste:
                    advarsler.append(f"{kid}: refuse med {len(liste)} sager. Sagerne er ignoreret")
                    liste = []
                gyldige = []
                for rang, s in enumerate(liste, start=1):
                    sagsid = str(s.get("sagsid", "")).strip().upper()
                    if sagsid not in sager:
                        opfundne.append(f"{kid}: {sagsid}")
                    elif sagsid not in {g[0] for g in gyldige}:
                        gyldige.append((sagsid, rang, (s.get("begrundelse") or "").strip()))
                if behavior == "answer" and not gyldige:
                    advarsler.append(f"{kid}: answer uden gyldige sager. Gemt som refuse")
                    behavior = "refuse"

                cur.execute(
                    "update kandidater set claude_behavior = %s, claude_note = %s, claude_importeret = now() "
                    "where id = %s",
                    (behavior, (d.get("note") or "").strip() or None, kid),
                )
                # Alt, Claude ikke nævner, er ikke relevant ifølge Claude
                cur.execute(
                    "update kandidat_pool set claude_relevant = false, claude_rang = null, claude_begrundelse = null "
                    "where kandidat_id = %s",
                    (kid,),
                )
                for sagsid, rang, begrundelse in gyldige:
                    cur.execute(
                        "insert into kandidat_pool (kandidat_id, sagsid, claude_relevant, claude_rang, claude_begrundelse) "
                        "values (%s, %s, true, %s, %s) on conflict (kandidat_id, sagsid) do update set "
                        "claude_relevant = true, claude_rang = excluded.claude_rang, "
                        "claude_begrundelse = excluded.claude_begrundelse returning (xmax = 0)",
                        (kid, sagsid, rang, begrundelse),
                    )
                    tilfoejet += cur.fetchone()[0]  # xmax = 0 betyder, at rækken er ny
                relevante += len(gyldige)
                refuse += behavior == "refuse"
    finally:
        con.close()

    mangler = sorted(kandidater - set(svar))
    logning(f"Importeret: {len(svar) - len([a for a in advarsler if 'sprunget over' in a])} kandidater, "
            f"{relevante} relevante sager ifølge Claude, {tilfoejet} af dem var ikke i poolen og er tilføjet. "
            f"{refuse} kandidater uden relevante sager (refuse).")
    for a in advarsler:
        logning(f"  ADVARSEL: {a}")
    if opfundne:
        logning(f"  {len(opfundne)} sagsid'er findes ikke i videnbasen og er sprunget over: {', '.join(opfundne)}")
    if mangler:
        logning(f"  {len(mangler)} kandidater har endnu intet svar fra Claude: {', '.join(mangler)}")


if __name__ == "__main__":
    filer = [Path(a) for a in sys.argv[1:]] or sorted(MAPPE.glob("svar*.jsonl"))
    main(filer)
