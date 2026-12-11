"""Indlæser Claudes forslag til facit (fra Claude Cowork, se evals/claude/prompt.md).

Cowork skriver sine svar direkte som evals/claude/svar-del-1.jsonl, svar-del-2.jsonl ... Kør derefter:
    docker compose run --rm app python -m evals.importer_claude
    docker compose run --rm app python -m evals.importer_claude evals/claude/svar-del-2.jsonl   # kun én fil

Hvad der sker:
    - For hver kandidat i svaret gemmes Claudes behavior (answer/refuse) og note.
    - Claude har set alle sager, så hver sag i poolen, som Claude IKKE nævner, får claude_grad = 0.
    - Sager, Claude nævner, får claude_grad 2 (kernesag) eller 1 (nær variant eller delvis løsning) med begrundelse.
      Graden læses fra feltet "grad", eller fra starten af begrundelsen, hvis feltet mangler.
      Er en sag ikke i poolen, tilføjes den.
    - refuse med en note, der begynder med "For vagt" eller "Tvetydigt", bliver til clarify.
    - Dine egne mærker (kolonnerne grad og behavior) røres aldrig.
    - Sagsid'er, som ikke findes i videnbasen (Claude har opfundet dem), springes over og tælles.
Scriptet kan køres igen. En ny import af samme kandidat erstatter Claudes tidligere forslag.
"""

import json
import sys
from collections import Counter
from pathlib import Path

from faelles.db import forbind
from faelles.logning import logning

MAPPE = Path(__file__).resolve().parent / "claude"


GRADER = {"samme": 2, "variant": 1, "delvis": 1}
# Svarfilerne fra 11-12-2026 har ikke feltet "grad", men skriver graden først i begrundelsen
LAVERE_GRAD = ("Nær variant", "Delvis:", "Andet Facility-forhold", "Andet lønforhold",
               "Anden mistænkelig mail", "Anden phishing-mail")


def find_grad(sag):
    """2, 1 eller None, hvis feltet grad har en ukendt værdi."""
    if "grad" in sag:
        return GRADER.get(sag["grad"])
    return 1 if (sag.get("begrundelse") or "").startswith(LAVERE_GRAD) else 2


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

            opfundne, tilfoejet, antal_grad, antal_adfaerd, advarsler = [], 0, Counter(), Counter(), []
            for kid, d in sorted(svar.items()):
                if kid not in kandidater:
                    advarsler.append(f"{kid}: findes ikke blandt kandidaterne, sprunget over")
                    continue
                behavior = d.get("behavior")
                liste = d.get("relevante") or []
                if behavior not in ("answer", "refuse", "clarify"):
                    advarsler.append(f"{kid}: ukendt behavior {behavior!r}, sprunget over")
                    continue
                if behavior != "answer" and liste:
                    advarsler.append(f"{kid}: {behavior} med {len(liste)} sager. Sagerne er ignoreret")
                    liste = []
                gyldige = []
                for rang, s in enumerate(liste, start=1):
                    sagsid = str(s.get("sagsid", "")).strip().upper()
                    if sagsid not in sager:
                        opfundne.append(f"{kid}: {sagsid}")
                    elif find_grad(s) is None:
                        advarsler.append(f"{kid}: {sagsid} har ukendt grad {s['grad']!r}. Sagen er ignoreret")
                    elif sagsid not in {g[0] for g in gyldige}:
                        gyldige.append((sagsid, rang, (s.get("begrundelse") or "").strip(), find_grad(s)))
                if behavior == "answer" and not gyldige:
                    advarsler.append(f"{kid}: answer uden gyldige sager. Gemt som refuse")
                    behavior = "refuse"
                if behavior == "refuse" and (d.get("note") or "").startswith(("For vagt", "Tvetydigt")):
                    behavior = "clarify"

                cur.execute(
                    "update kandidater set claude_behavior = %s, claude_note = %s, claude_importeret = now() "
                    "where id = %s",
                    (behavior, (d.get("note") or "").strip() or None, kid),
                )
                # Alt, Claude ikke nævner, er ikke relevant ifølge Claude
                cur.execute(
                    "update kandidat_pool set claude_grad = 0, claude_rang = null, claude_begrundelse = null "
                    "where kandidat_id = %s",
                    (kid,),
                )
                for sagsid, rang, begrundelse, grad in gyldige:
                    cur.execute(
                        "insert into kandidat_pool (kandidat_id, sagsid, claude_grad, claude_rang, claude_begrundelse) "
                        "values (%s, %s, %s, %s, %s) on conflict (kandidat_id, sagsid) do update set "
                        "claude_grad = excluded.claude_grad, claude_rang = excluded.claude_rang, "
                        "claude_begrundelse = excluded.claude_begrundelse returning (xmax = 0)",
                        (kid, sagsid, grad, rang, begrundelse),
                    )
                    tilfoejet += cur.fetchone()[0]  # xmax = 0 betyder, at rækken er ny
                antal_grad.update(g[3] for g in gyldige)
                antal_adfaerd[behavior] += 1
    finally:
        con.close()

    mangler = sorted(kandidater - set(svar))
    logning(f"Importeret: {len(svar) - len([a for a in advarsler if 'sprunget over' in a])} kandidater, "
            f"{antal_grad[2]} kernesager og {antal_grad[1]} nære varianter. {tilfoejet} af sagerne var ikke i poolen og er "
            f"tilføjet. Adfærd: {dict(antal_adfaerd)}")
    for a in advarsler:
        logning(f"  ADVARSEL: {a}")
    if opfundne:
        logning(f"  {len(opfundne)} sagsid'er findes ikke i videnbasen og er sprunget over: {', '.join(opfundne)}")
    if mangler:
        logning(f"  {len(mangler)} kandidater har endnu intet svar fra Claude: {', '.join(mangler)}")


if __name__ == "__main__":
    filer = [Path(a) for a in sys.argv[1:]] or sorted(MAPPE.glob("svar*.jsonl"))
    main(filer)
