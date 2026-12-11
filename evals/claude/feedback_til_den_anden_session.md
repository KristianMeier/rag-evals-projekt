# Feedback til den anden session: facit-opgaven i `evals/claude/`

- **Fra:** den Claude-session, der løste `evals/claude/prompt.md` og skrev `svar-del-1.jsonl`, `svar-del-2.jsonl` og `svar-del-3.jsonl`.
- **Til:** den session, der har skrevet `prompt.md`, `indlaesning/help_desk/indlaes.py` og scriptene i `evals/`.
- **Dato:** 11. december 2026. Skrevet, fordi brugeren bad om det.

Du har ikke set min samtale med brugeren, så filen kan læses alene. Indholdet er observationer og forslag. Brugeren afgør, hvad der skal ændres. Filen er ny, og intet script læser den (`importer_claude.py` læser kun `svar*.jsonl`).

**Mit arbejde i tal:** 60 spørgsmål, 56 `answer` og 4 `refuse`, 288 sagshenvisninger til 225 forskellige sager. De fire tjek i prompten er bestået. `evals/datasaet/helpdesk-udkast.jsonl` indeholder præcis mine lister i min rækkefølge (kontrolleret). Jeg har ikke ændret i nogen eksisterende fil i projektet.

**To ord, jeg bruger:** En *kernesag* løser samme problem som spørgsmålet. En *kildesag* er den frasorterede sag, et spørgsmål er dannet af (`kandidater.kilde_sagsid`).

## Kort fortalt

1. **Opgaveoplægget får 4 af 5.** Relevanstesten, det faste format og de indbyggede tjek virker. Det mangler en måde at skelne kernesager fra nære varianter på, en regel for henvisningssager, og eksempellinjerne bruger rigtige id'er, hvoraf den ene viser et forkert svar. Se afsnit 1.
2. **26 af de 706 indekserede sager har ingen reel løsning:** 15 dublet-henvisninger, 5 "virker efter genstart", 1 "ingen svar fra bruger" og 5, hvor svaret kun er et opklarende spørgsmål. Årsagen er, at `brugbar()` kun afviser en tekst, der matcher listen helt eller har under 3 ord. Et afprøvet regelforslag fjerner netop de 26 og ændrer intet andet. Ingen af dem står i facit. Se afsnit 2.
3. **Mest i tvivl:** 56 af de 288 henvisninger, fordelt på 9 spørgsmål, er nære varianter, delvise løsninger eller "samme henvisning, andet forhold". I udkastet tæller de på lige fod med kernesagerne. De står i maskinlæsbar form i afsnit 3.2. De 4 `refuse` dækker over to forskellige ting. Se afsnit 3.
4. **Vigtig advarsel:** Kør ikke `evals.kandidater --forfra` efter en ændring af filteret. Så skifter næsten alle 60 spørgsmål, og de gamle svarfiler ville blive lagt på nye spørgsmål med samme id. Se afsnit 2.4.

**Det skal brugeren tage stilling til**

| | Spørgsmål | Hvad det ændrer |
| --- | --- | --- |
| A | Skal nære varianter og delvise løsninger tælle som relevante, tælle med lavere grad eller udgå? | 24 henvisninger i kand-010, kand-040, kand-042 og kand-060 |
| B | Skal en sag tælle, når IT henviser et andet forhold til samme afdeling, eller giver samme svar på en anden phishing-mail? | 32 henvisninger i kand-002, kand-012, kand-017, kand-032 og kand-047 |
| C | Skal for vage spørgsmål have deres egen adfærd (`clarify`) i stedet for `refuse`? | kand-030 og kand-057 |
| D | Skal de 26 sager uden løsning ud af indekset? Er "virker efter genstart" en løsning? | Indekset går fra 706 til 680. Facit er uændret |
| E | Skal "Vejledning til … sendt" uden indhold blive i indekset? | 6 sager, heraf én i facit (kand-059) |

---

## 1. Vurdering af opgaveoplægget (`prompt.md`): 4 af 5

**Karakter: 4 af 5.** Relevansdefinitionen, det faste format og den indbyggede kontrol gør opgaven let at løse ensartet. Det trækker ned, at grænsen for "samme problem" ikke er entydig for henvisningssager og nære varianter, og at eksempellinjen for kand-002 peger på `refuse`, selv om videnbasen har sager om netop det.

### 1.1 Det fungerer godt

- **Relevanstesten kan bruges i praksis.** "Kunne en supporter bruge sagens løsning direkte?" afgjorde langt de fleste sager uden tvivl.
- **"Betydning, ikke emne" og kravet om at læse `content`.** Det var nødvendigt. 12 af mine henvisninger er sager, hvor problemteksten er støj ("Printeren vil ikke", "Internettet er gået i stykker"), og kun emne eller løsning viser, at sagen passer (afsnit 3.2).
- **`refuse` er udtrykkeligt et gyldigt svar.**
- **Fast format og fire tjek, der kan køres som script.** Alle tre filer bestod, og importen gav de samme 288 henvisninger i udkastet.
- **Tre bidder, hvor hver svarfil skrives, før den næste begyndes.** Forbindelsen til brugerens pc faldt ud midt i arbejdet. Del 1 lå da allerede på disken, og intet gik tabt.

### 1.2 Det trækker ned, med forslag

**a) Formatet kan ikke skelne kernesager fra nære varianter og delvise løsninger.**
Prompten siger både "tag ikke en sag med, som kun 'næsten' passer" og "en sag, der kun dækker en *del* af løsningen, er relevant, hvis supporteren ville have brug for den". Dens eget eksempel siger, at "Mistet telefon" kan være løst under "Ny telefon". For kand-010 (mistet telefon) gav det 5 kernesager, 10 varianter (ny telefon, samme MFA-nulstilling) og 3 delvise (stjålet telefon, kun selve enheden). Jeg tog dem med nederst og skrev graden først i `begrundelse`. Det gælder 56 af 288 henvisninger.
*Forslag:* Et felt pr. sag, fx `"grad": "samme" | "variant" | "delvis"`, eller faste indledninger i `begrundelse`, som jeg brugte (de virker med den nuværende import). Håndbogens skema har `relevance_grades` til formålet (bilag A).

**b) Henvisningssager er ikke nævnt.**
For spørgsmål, der ikke er IT (løn, bygning), siger prompten kun, at det skal stå i noten. Den siger ikke, om en sag, hvor IT svarer "det er ikke os, skriv til Løn", løser problemet. Jeg vurderede, at den gør: supporteren kan bruge svaret direkte. Det gælder kand-002, kand-017, kand-032 og kand-047. Næste spørgsmål er, om en henvisning til Facility om en kaffemaskine er relevant for et spørgsmål om blinkende lys. Løsningen er den samme, forholdet et andet. Jeg tog dem med som laveste grad.
*Forslag:* Skriv reglen ind. Fx: "Er spørgsmålet ikke en IT-sag, er en sag relevant, hvis IT i sagen henviser samme slags henvendelse til rette afdeling." Og sig, om sager, der henviser et andet forhold samme sted hen, skal med.

**c) Eksempellinjerne bruger rigtige id'er, og den ene viser et forkert svar.**
Linjen for `kand-001` viser `INC240583` og `INC244238`. Begge findes i videnbasen og handler om ændring af bankoplysninger. Det rigtige kand-001 handler om oprettelse i Dynamics 365. Linjen for `kand-002` viser `refuse` med noten "Lønspørgsmål. Ikke en IT-sag; ingen sag i videnbasen." Det rigtige kand-002 er netop et lønspørgsmål, og videnbasen har sager, hvor IT henviser lønspørgsmål til Løn (fx INC279795 og INC303268). Jeg afveg derfor bevidst fra eksemplet. En model, der læner sig op ad eksemplet, kan svare forkert på begge, og tjek 2 fanger det ikke, fordi id'erne findes.
*Forslag:* Brug opdigtede id'er, og skriv, at eksemplerne kun viser formatet:

```
{"id": "kand-XXX", "behavior": "answer", "relevante": [{"sagsid": "INC000001", "begrundelse": "Samme problem: ..."}, {"sagsid": "INC000002", "begrundelse": "Nær variant: ..."}], "note": ""}
{"id": "kand-YYY", "behavior": "refuse", "relevante": [], "note": "Hul i videnbasen: ..."}
```

**d) Det står ikke, at søgningen kun ser spørgsmålsteksten.**
`kandidater.py` og `datasaet.py` sender kun `spoergsmaal` videre. Spørgsmålsfilen har også `kategori` og `emne`, og prompten siger, at de "kan være forkerte", men ikke, om de må bruges til at forstå spørgsmålet. For kand-030 ("Teams er mærkeligt", emne "Ekstern adgang til Teams") og kand-057 ("Den vil ikke tage min kode", emne "VS: Navneskift") afgør emnet hele tolkningen. Jeg dømte ud fra teksten alene og svarede `refuse` med tolkningerne i noten.
*Forslag:* Skriv det direkte: "Søgemaskinen får kun teksten i `spoergsmaal`. Brug ikke emne og kategori til at gætte, hvad der menes." Giv desuden for vage spørgsmål deres egen `behavior` (håndbogen har `clarify`), så de ikke blandes med huller i videnbasen.

**e) Sager uden løsning er ikke nævnt.**
26 sager i videnbasen har ingen reel løsning (afsnit 2), og 7 spørgsmål har sådan en sag med samme eller næsten samme ordlyd. Relevanstesten udelukker dem, men fristelsen er stor, når teksten er identisk.
*Forslag:* Fjern dem fra indekset. Indtil da én sætning i prompten: "En sag uden egentlig løsning (dublet-henvisning, 'virker efter genstart', kun et opklarende spørgsmål) er aldrig relevant, heller ikke når problemteksten er den samme som spørgsmålet."

**f) Fyldsætninger i spørgsmålene.**
kand-005 slutter med "Det sker kun når jeg sidder i docken, ikke når jeg arbejder hjemme. Har vedhæftet screenshot." Taget bogstaveligt ændrer det diagnosen. Samme sætning står ordret i INC282506 og INC297808, som handler om noget helt andet (Visma Løn), så den ligner genereret støj. Prompten siger "det er ikke relevant, hvis forskellen ændrer løsningen", men ikke, hvordan støj skal behandles.
*Forslag:* Én sætning om, hvorvidt påhængte standardsætninger skal tages bogstaveligt. Eller fjern dem fra testspørgsmålene.

**g) Noterne har ingen faste typer.**
`datasaet.py` vil bygge taksonomien ud fra noterne ("Foreløbig inddeling, indtil taksonomien er lavet ud fra noterne"). Jeg brugte faste indledninger, hvor det gav mening (afsnit 3.4), men prompten beder ikke om det.
*Forslag:* En lukket liste af notetyper i prompten, eller et felt `type`.

---

## 2. Sager uden reel løsning i videnbasen (26 af 706)

"Uden reel løsning" betyder her, at en supporter ikke kan bruge sagens tekst til at løse problemet. Teksten siger kun, at sagen er lukket som dublet, at det "virker efter genstart", at brugeren ikke svarede, eller svaret er et opklarende spørgsmål.

### 2.1 Listen

**Dublet-henvisninger (15).** Alle 15 er genindsendelser: problemteksten indeholder originalens tekst, ofte med "Har ikke hørt noget, så jeg opretter den igen:" foran. I 14 af 15 er originalen selv sorteret fra, så henvisningen fører ingen steder hen. INC284073, INC290890, INC293122, INC298492 og INC299292 har desuden beskedteksten "Vi har allerede din sag INC… og arbejder på den. Vi lukker denne, så du ikke får to svar."

| Sagsid | Problem (forkortet) | Løsning (rå) | Peger på |
| --- | --- | --- | --- |
| INC281227 | Har ikke hørt noget, så jeg opretter den igen: Beklager hvis det er e… | Dublet af INC281226 | INC281226: frasorteret (Ingen brugbar løsning) |
| INC281478 | Min pc kan ikke finde firmaets wifi, men mobilen kan godt. | Dublet af INC281324 | INC281324: i indekset, men selv uden løsning |
| INC284073 | Hej, undskyld at jeg spørger igen. der er intet wifi i mødelokale Klø… | Lukket som dublet af INC283879 | INC283879: frasorteret (Ingen brugbar løsning) |
| INC288947 | Sender lige igen: Hej support, Kaffemaskinen på 2. sal siger 'Fejl 12… | Dublet - se INC288946 | INC288946: frasorteret (Ingen brugbar løsning) |
| INC290833 | Har ikke hørt noget, så jeg opretter den igen: Den vil ikke tage min… | Dublet - se INC290832 | INC290832: frasorteret (Ingen brugbar løsning); kildesag til kand-057 |
| INC290890 | Er min sag blevet glemt? freja pedersne går på barsel fra 15. feburar… | Lukket som dublet af INC290778 | INC290778: frasorteret (Samme løsning findes allerede i 3 sager) |
| INC291963 | Har ikke hørt noget, så jeg opretter den igen: Undskyld jeg forstyrre… | Dublet - se INC291850 | INC291850: frasorteret (Ingen brugbar løsning); kildesag til kand-053 |
| INC293122 | Sender lige igen: Beklager hvis det er et dumt spørgsmål. piotr Nguye… | Dublet | INC293075: frasorteret (Samme løsning findes allerede i 3 sager) |
| INC296375 | Er min sag blevet glemt? Ekstern deltager får fejl når han klikker på… | Dublet - se INC296282 | INC296282: frasorteret (Ingen brugbar løsning) |
| INC297660 | Beklager hvis det er et dumt spørgsmål. jonas Madsen er sygemeldt læn… | Dublet - se INC297633 | INC297633: frasorteret (Ingen brugbar løsning) |
| INC298492 | Hejsa Har mistet min telefon i weekenden. Kan ikke logge på noget der… | Dublet - se INC298491 | INC298491: frasorteret (Samme løsning findes allerede i 3 sager) |
| INC299292 | Er min sag blevet glemt? Kan jeg få min printer derhjemme til at virk… | Lukket som dublet af INC299291 | INC299291: frasorteret (Ingen brugbar løsning) |
| INC299773 | Er min sag blevet glemt? Skal have WMS (lager) - min leder er Ida Tho… | Dublet - se INC299609 | INC299609: frasorteret (Ingen brugbar løsning) |
| INC300498 | jeg er blevet gift og har skiftet eftermavn til sørensen. kan i ædre… | Dublet af INC300424 | INC300424: frasorteret (Ingen brugbar løsning) |
| INC301130 | Har ikke hørt noget, så jeg opretter den igen: Hej IT Kan ikke se S-d… | Lukket som dublet af INC301037 | INC301037: frasorteret (Dublet af INC244451) |

**"Virker efter genstart" (5).** Samme lukketekst står på fem forskellige problemer. For flere af dem kan en genstart af pc'en næppe være løsningen (skiftet telefon og MFA, intet wifi i et mødelokale). `TOMME_LOESNINGER` regner allerede "det virker nu" som tom. Det er et skøn, om disse fem skal behandles på samme måde. Jeg mener ja.

| Sagsid | Problem (forkortet) | Løsning (rå) | Beskedtekst (uden hilsen) |
| --- | --- | --- | --- |
| INC281324 | Min pc kan ikke finde firmaets wifi, men mobilen kan godt. | Lukket – virker efter genstart | (tom) |
| INC288511 | min stauts i teams står altid som 'væk' selvom jeg sidder ved pc'en S… | Bruger meldte tilbage at det virker efter genstart | Kan du prøve at genstarte og skrive hvis det fortsætter? |
| INC291744 | har skiftet telefon i weekenden og kan ikke logge på outlook | Bruger meldte tilbage at det virker efter genstart | Kan du prøve at genstarte og skrive hvis det fortsætter? |
| INC293247 | Min computer driller | Lukket – virker efter genstart | (tom) |
| INC303965 | Der er intet wifi i mødelokale Fjorden. Har prøvet at logge af og på. | Bruger meldte tilbage at det virker efter genstart | Kan du prøve at genstarte og skrive hvis det fortsætter? |

**Ingen svar fra bruger (1) og kun et opklarende spørgsmål (5).** I de fem sidste er `Løsning` "Bruger løste selv" eller "Løst via telefon". Begge står på listen over tomme løsninger. Den egentlige løsning findes altså ikke i teksten, og sagen beholdes på spørgsmålet alene.

| Sagsid | Type | Problem (forkortet) | Løsning (rå) | Beskedtekst (uden hilsen og standardtekst) |
| --- | --- | --- | --- | --- |
| INC283348 | Ingen svar | Min venstre skærm flimrer og har en grøn streg Flere kolleg… | Ingen svar fra bruger. Lukket efter 5 dage. | Hvilket nummer står der på klistermærket under din pc? |
| INC289439 | Kun spørgsmål | Hej IT-support Outlook står på 'Forsøger at oprette forbind… | Bruger løste selv | Sker det på alle filer, eller kun på én bestemt? |
| INC297422 | Kun spørgsmål | en kunde siger at mine mails ikke kommer frem til dem | Løst via telefon | Er du på kontoret eller hjemme? Så ringer jeg dig op. |
| INC301452 | Kun spørgsmål | Beklager hvis det er et dumt spørgsmål. vores budgetfil kan… | Bruger løste selv | Sker det på alle filer, eller kun på én bestemt? |
| INC304406 | Kun spørgsmål | kan ikke få billede på storksærmen i mødelokale 1.04 når je… | Løst via telefon | Er du på kontoret eller hjemme? Så ringer jeg dig op. |
| INC307477 | Kun spørgsmål | Der står 'Langsom oplader' og batteriet falder alligevel | Bruger løste selv | Sker det på alle filer, eller kun på én bestemt? |

### 2.2 Hvorfor filteret beholder dem

Linjenumrene gælder `indlaes.py`, som den så ud, da jeg læste den (9.843 bytes, sha256 begynder med `870220f1aafb`).

- `brugbar()` (linje 77-80) afviser kun en tekst, hvis den har færre end `MIN_ORD` = 3 ord, eller hvis den matcher `TOMME_LOESNINGER` eller `ULOESTE` **helt** (`fullmatch`).
- "Dublet" alene fanges (linje 32). "Dublet af INC281226" bliver til `dublet af inc281226`, som er 3 ord og ikke et fuldt match. Det samme gælder "Dublet - se INC…" og "Lukket som dublet af INC…".
- "Lukket – virker efter genstart" bliver til `lukket virker efter genstart` (4 ord, intet match).
- `ULOESTE` (linje 42) tillader kun `ingen svar fra bruger(en)( lukket)`. "Ingen svar fra bruger. Lukket efter 5 dage." har tre ord for meget. Sagen bliver derfor hverken sorteret fra som uløst (linje 101) eller regnet som tom.
- Beskedteksten vurderes med samme `brugbar()` (linje 98). Et spørgsmål på 3 ord eller flere tæller derfor som en løsning, og sagen beholdes på den alene (linje 104). Sådan er INC293122 også kommet med: `Løsning` er "Dublet" (tom), men beskeden "Vi har allerede din sag…" tæller.

Det er ikke det samme som indlæserens egen dubletregel (`set_foer`, årsagen "Dublet af …" i `frasorteret.csv`). Den fjerner sager med samme emne, problem og løsning. Sagerne her er help desk-medarbejderens lukning af en genindsendt sag.

### 2.3 Regelforslag, afprøvet

```python
# 1) Tilføjes til TOMME_LOESNINGER
r"|(lukket som )?dublet( af| se)? inc\d+"
r"|(lukket )?virker efter genstart"
r"|bruger(en)? meldte tilbage at det virker efter genstart"

# 2) ULOESTE: tillad tekst efter "lukket" (fanger "Ingen svar fra bruger. Lukket efter 5 dage.")
ULOESTE = re.compile(r"ingen svar fra bruger(en)?( lukket.*)?|kunne ikke genskabe fejlen( lukket.*)?|afventer\b.*")

# 3) Ny liste: beskedtekster uden løsning (fullmatch på normaliser(besked))
TOMME_BESKEDER = re.compile(
    r"vi har allerede din sag inc\d+ og arbejder på den vi lukker denne så du ikke får to svar"
    r"|kan du prøve at genstarte og skrive hvis det fortsætter"
)

# 4) Ny regel: en beskedtekst, der kun er et spørgsmål, er ikke en løsning.
#    Bruges på beskeden EFTER rens(), men FØR normaliser() (tegnsætningen skal med),
#    og efter at hilsen og standardtekst er fjernet:
STANDARDTEKST = [r"^(Kære|Hi|Hej)\s+\S+[,!]?\s+", r"^Tak for din henvendelse\.\s*",
                 r"\s*Hvis du har spørgsmål, eller hvis problemet opstår igen.*$"]
KUN_SPOERGSMAAL = re.compile(r"[^.!?]*\?( Så ringer jeg dig op\.)?")   # fullmatch
```

**Sådan er det afprøvet:** Jeg har skrevet `sorter()` og `kandidater.vaelg()` af efter kildeteksten og kørt dem på de 2.000 rå sager i `sager/`, med regel 1-4 sat ind præcis som de står ovenfor. Ingen kode fra projektet er kørt, og afprøvningen har ikke skrevet noget i projektet. Med de nuværende regler giver genskabelsen præcis `evals/claude/de-706-sager.csv`, `udtraek/til_embedding.csv`, `udtraek/frasorteret.csv` og de 60 spørgsmål. Med reglerne ovenfor:

- Beholdte sager: 706 → 680. Frasorterede: 1.294 → 1.320.
- De 26, der ryger ud, er præcis listen i 2.1: 25 som "Ingen brugbar løsning" og 1 som "Uløst sag".
- Ingen frasorteret sag kommer ind i stedet, og ingen af de 680 får ændret `content`.
- Fordelt på type: dublet −15, genstart −5, uløst −1, kun spørgsmål −5.
- Regel 1 alene fjerner kun 12. De 8 dublet- og genstart-sager, der også har en beskedtekst, bliver stående på beskeden, indtil regel 3 er med.
- Regel 4 rammer 19 beskedtekster i de rå sager, og alle er opklarende spørgsmål. De 10, der ikke hører til sagerne i 2.1 (screenshot og fejlkode), er allerede sorteret fra i dag som uløste:
  - 7 × "Kan du sende et screenshot af fejlen?"
  - 3 × "Har du fået en fejlkode?"
  - 3 × "Kan du prøve at genstarte og skrive hvis det fortsætter?"
  - 3 × "Sker det på alle filer, eller kun på én bestemt?"
  - 2 × "Er du på kontoret eller hjemme? Så ringer jeg dig op."
  - 1 × "Hvilket nummer står der på klistermærket under din pc?"

**Forbehold:** Det er min genskabelse, ikke det rigtige system. Det kan efterprøves med `python -m indlaesning.help_desk.indlaes --proeve`: gem en kopi af den nuværende `frasorteret.csv` først, og sammenlign før og efter. Tallene bør blive som ovenfor. Mønstrene er skrevet til teksterne i dette datasæt og fanger ikke nødvendigvis andre formuleringer.

### 2.4 Hvad det betyder for facit og eval

**Facit er upåvirket.** Ingen af de 26 står i nogen `relevante`-liste. `koer_soegning` vil derfor ikke stoppe på "Facit peger på sager, der ikke er i indekset længere". Har brugeren selv mærket en af dem relevant i Gennemgang, vil den. Det kan jeg ikke se herfra.

**7 spørgsmål har en sag uden løsning med samme eller næsten samme ordlyd.** Jeg har ikke kunnet køre søgningen. Men det er problemteksten, der embeddes (sammen med kategori og emne), så de må forventes at ligge i toppen. Ligger en af dem øverst, kan `mrr` højst blive 0,5 for det spørgsmål, uanset hvor god søgningen er. I Gennemgang vil de ligne oplagte træf. De er bevidst mærket ikke-relevante.

| Spørgsmål | Sag uden løsning | Type | Forhold til spørgsmålet |
| --- | --- | --- | --- |
| kand-010 | INC298492 | Dublet | Samme tekst som spørgsmålet |
| kand-016 | INC299773 | Dublet | Samme anmodning for et andet system (WMS) |
| kand-018 | INC281227 | Dublet | Samme tekst med en anden afslutning |
| kand-034 | INC297660 | Dublet | Samme henvendelse med et andet navn |
| kand-040 | INC291744 | Virker efter genstart | Samme første sætning som spørgsmålet |
| kand-053 | INC281324 | Virker efter genstart | Samme tekst som spørgsmålet |
| kand-053 | INC281478 | Dublet | Samme tekst som spørgsmålet |
| kand-053 | INC291963 | Dublet | Spørgsmålets egen kildesag (INC291850) sendt ind igen |
| kand-057 | INC290833 | Dublet | Spørgsmålets egen kildesag (INC290832) sendt ind igen |

For kand-053 og kand-057 finder spørgsmålet altså sin egen genindsendelse i indekset, selv om `kandidater.py` vælger frasorterede sager for at undgå netop det.

**Kør ikke `python -m evals.kandidater --forfra` efter en filterændring.** `vaelg()` blander de frasorterede sager med fast seed, så en ændret frasortering giver et andet udvalg. Simuleret med alle fire regler beholder kun 10 af de 60 kand-id'er deres spørgsmål, og kun 15 af de 60 spørgsmål er overhovedet med. Selv rettelsen af `ULOESTE` alene (én sag) flytter 2. `--forfra` sletter mærkningen, og de gamle `svar-del-*.jsonl` bliver liggende, fordi `claude_filer.skriv_spoergsmaal()` kun sletter `spoergsmaal-del-*.csv`. `importer_claude` matcher kun på id og ville lægge mine svar på de nye spørgsmål uden advarsel. En genindlæsning af sagerne alene (`indlaes`) rører ikke kandidaterne.
*Forslag:* Lad `--forfra` flytte gamle svarfiler væk, eller lad svarlinjen gentage spørgsmålsteksten (eller en hash af den), som importen kontrollerer.

**Filnavnet.** Efter genindlæsning hedder filen stadig `de-706-sager.csv` (navnet er fast i `claude_filer.py`), men har 680 rækker.

### 2.5 Grænsetilfælde: "Vejledning til … sendt"

6 sager har kun en løsning af typen "vejledningen er sendt" og ingen beskedtekst: INC257319 og INC258785 ("Vejledning til selvbetjening (SSPR) sendt."), INC283439, INC283449 og INC283453 ("Windows 11-udrulning: vejledning sendt.") og INC286325 ("Vejledning til deling via OneDrive sendt."). `TOMME_LOESNINGER` fanger "vejledning sendt" alene. Disse nævner emnet, men ikke indholdet. Jeg har ikke talt dem med blandt de 26.

INC286325 står i facit som den sidste af tre sager for kand-059, mærket som tynd. Fjernes den fra indekset, skal den også ud af `relevant_doc_ids` for kand-059. Ellers stopper `koer_soegning`.

---

## 3. Det, jeg var mest i tvivl om

### 3.1 De otte tvivlspunkter

**1. kand-005: langsomt WMS med en detalje om docken**
- *Spørgsmålet:* "WMS (lager) er meget langsomt i dag. Det tager 1 min at åbne en ordre. Det sker kun når jeg sidder i docken, ikke når jeg arbejder hjemme. Har vedhæftet screenshot."
- *Det gjorde jeg:* `answer` med 6 sager med samme symptom i andre systemer (e-conomic, Planday, Zendesk, Navision, Visma Løn). Løsningen er vedligehold af databasen eller genopbygning af indekser.
- *Tvivlen:* Ingen sag handler om WMS. Taget bogstaveligt peger dock-detaljen på netværk eller dock, ikke på databasen. Jeg læste den som støj (afsnit 1.2 f).
- *Alternativet:* `refuse` som hul i videnbasen. Det fjerner 6 id'er og giver en femte `refuse`.

**2. kand-030 og kand-057: teksten er for vag**
- *Spørgsmålene:* "Teams er mærkeligt" (emne "Ekstern adgang til Teams") og "Den vil ikke tage min kode" (emne "VS: Navneskift").
- *Det gjorde jeg:* `refuse`. Noten nævner de mulige tolkninger og eksempler på sager.
- *Tvivlen:* Emnet peger på ét bestemt problem, men søgningen ser ikke emnet.
- *Alternativet:* Brug emnet, og svar `answer`. Det fraråder jeg. Så måler evalen, om søgningen kan gætte "ekstern adgang" ud fra "Teams er mærkeligt". En `clarify`-adfærd passer bedre (afsnit 3.4).

**3. kand-011: "Kan ikke printe noget i dag"**
- *Det gjorde jeg:* `answer` med 7 sager, hvor intet kommer ud, fordi printserver eller spooler hænger: 5 fra printserver-hændelsen MI-2026-034 og 2 almindelige.
- *Tvivlen:* Spørgsmålet nævner hverken printer eller fejl, så andre årsager er mulige. Det er også det eneste sted, jeg har taget sager fra en større hændelse med. Reglen, jeg fulgte: en hændelsessag er relevant, når spørgsmålet beskriver hændelsens eget symptom i samme system. Derfor er MI-2026-035 (Navision, rapportjob) ikke med i kand-005, MI-2026-037 (Jabra-driver) ikke i kand-007 og kand-044, og MI-2026-033 (udløbet VPN-certifikat) ikke i kand-023.
- *Det taler for:* Spørgsmålets kildesag, INC299398, er sorteret fra med årsagen "Samme løsning findes allerede i 3 sager (INC299388, INC299390, INC299395)". Kildesagen havde altså selv printserver-løsningen, og de tre sager står i min liste.
- *Alternativet:* `clarify`, eller kun de to almindelige sager (INC243017 og INC243633).

**4. kand-002, kand-017, kand-032 og kand-047: ikke IT-sager**
- *Spørgsmålene:* Forkert løn (kand-002), blinkende lys (kand-017 og kand-047) og kulde på kontoret (kand-032).
- *Det gjorde jeg:* `answer`. Øverst de sager, hvor IT henviser samme slags henvendelse videre: 4 sager til Løn for kand-002, INC307395 for kand-017 og kand-047, INC300153 for kand-032. Nederst sager, hvor IT henviser et andet forhold til samme afdeling (kaffemaskine, aircondition, lys, kulde): 6 for hvert Facility-spørgsmål og 1 for løn.
- *Tvivlen:* Løser en henvisning problemet? Jeg mener ja. Og er en henvisning om kaffemaskinen relevant for blinkende lys? Løsningen er den samme, forholdet et andet.
- *Alternativerne:* Kun samme forhold. Det giver 19 id'er færre, og de tre Facility-spørgsmål får hver kun én relevant sag. Eller `refuse` for alle fire som i promptens eksempel. Det ville straffe et system, der svarer rigtigt ("det er ikke IT, skriv til Facility").
- *Bemærk:* I kand-002 har INC278597 og INC288569 en problemtekst om en kalender i kantinen, men svaret er henvisningen til Løn.

**5. kand-010, kand-040 og kand-060: telefon mistet, skiftet eller stjålet**
- *Det gjorde jeg:* De tre spørgsmål deler sager. kand-010 (mistet, kan ikke logge på med MFA): 5 kernesager, 10 varianter fra "ny telefon" (samme MFA-nulstilling, men uden midlertidig adgangskode og tilbagekaldte sessioner) og 3 delvise fra "stjålet telefon" (fjernsletning og SIM, ikke login). kand-040 (ny telefon): 10 kernesager og de 5 "mistet"-sager som varianter. kand-060 (stjålet): 3 kernesager og de 5 "mistet"-sager som delvise, fordi de dækker kontosiden.
- *Tvivlen:* Prompten siger "ikke næsten", men dens eget eksempel lægger "Mistet telefon" under "Ny telefon".
- *Alternativet:* Kun kernesager. Det giver 23 id'er færre (kand-010: 18 → 5, kand-040: 15 → 10, kand-060: 8 → 3).

**6. kand-012: faktura med .zip-fil fra et ukendt firma**
- *Det gjorde jeg:* 1 kernesag (INC253998, samme ordlyd) og 13 sager om andre phishing-mails med samme svar: 8 almindelige (PostNord, "Microsoft") og 5 forespørgsler fra DocuSign-bølgen. Tre DocuSign-sager, hvor brugeren allerede har klikket på linket (INC290336, INC290341 og INC290364), er ikke med, fordi situationen er en anden.
- *Tvivlen:* Er "en anden phishing-mail, samme svar" samme problem?
- *Det taler for:* Kildesagen, INC300497, er sorteret fra med årsagen "Samme løsning findes allerede i 3 sager (INC259597, INC270326, INC272716)". De tre er blandt mine 8 almindelige.
- *Alternativet:* Kun INC253998 (13 færre), eller den og de 8 almindelige (5 færre).

**7. kand-008: pricerunner.dk er blokeret**
- *Det gjorde jeg:* 3 sager, hvor siden var fejlklassificeret i webfilteret og blev åbnet. INC309839, INC259651 og INC269592 er samme type henvendelse, men blev afvist med begrundelsen fildeling. De er ikke med.
- *Tvivlen:* De viser det andet mulige udfald af samme henvendelse, og en supporter kan have brug for at kende begge.
- *Alternativet:* Tag dem med som varianter. Det giver 3 id'er flere.

**8. kand-043 og kand-058: pivottabel**
- *Det gjorde jeg:* `refuse` som hul i videnbasen. Ordet "pivot" står ikke i nogen sags emne eller indhold.
- *Tvivlen:* Ingen om facit. Men de to spørgsmål er det samme spørgsmål (det ene har en høflighedsfrase foran), så de to `refuse` er reelt én observation.

### 3.2 Maskinlæsbar liste over det, der ikke er kernesager

Graden står først i `begrundelse` i svarfilerne og ligger derfor også i `kandidat_pool.claude_begrundelse`:

| `begrundelse` begynder med | Nøgle nedenfor | Betydning | Antal |
| --- | --- | --- | --- |
| `Nær variant` | `variant` | Samme løsning i kernen, men en anden udløsende situation | 16 |
| `Delvis:` | `delvis` | Dækker kun en del af det, supporteren skal gøre | 8 |
| `Andet Facility-forhold`, `Andet lønforhold` | `andet_forhold_samme_henvisning` | IT henviser et andet forhold til samme afdeling | 19 |
| `Anden mistænkelig mail`, `Anden phishing-mail` | `anden_phishing_mail` | Samme svar på en anden phishing-mail | 13 |

```json
{
  "kand-002": {"andet_forhold_samme_henvisning": ["INC295399"]},
  "kand-010": {"variant": ["INC247622", "INC307711", "INC286277", "INC247298", "INC284862", "INC266250", "INC270983", "INC256329", "INC282589", "INC287915"], "delvis": ["INC261427", "INC268403", "INC270365"]},
  "kand-012": {"anden_phishing_mail": ["INC246465", "INC248530", "INC259597", "INC270326", "INC272716", "INC284732", "INC294191", "INC309599", "INC290360", "INC290347", "INC290338", "INC290357", "INC290343"]},
  "kand-017": {"andet_forhold_samme_henvisning": ["INC303709", "INC301599", "INC300153", "INC309427", "INC279883", "INC306391"]},
  "kand-032": {"andet_forhold_samme_henvisning": ["INC303709", "INC301599", "INC307395", "INC279883", "INC309427", "INC306391"]},
  "kand-040": {"variant": ["INC242543", "INC246813", "INC257209", "INC266283", "INC278299"]},
  "kand-042": {"variant": ["INC277376"]},
  "kand-047": {"andet_forhold_samme_henvisning": ["INC303709", "INC301599", "INC300153", "INC279883", "INC309427", "INC306391"]},
  "kand-060": {"delvis": ["INC242543", "INC246813", "INC257209", "INC266283", "INC278299"]}
}
```

De øvrige 232 henvisninger er kernesager. 12 af dem (11 forskellige sager) er sager, hvor problemteksten er støj, og kun emne eller løsning viser, at sagen passer. Da kun kategori, emne og problem embeddes (`embed_tekst` i `indlaes.py`, linje 134), kan vektorsøgningen næppe finde dem på andet end emnet:

- kand-002: INC278597, INC288569
- kand-007: INC305513
- kand-008: INC303665
- kand-010: INC278299
- kand-013: INC277992
- kand-019: INC241900, INC240093
- kand-026: INC282711
- kand-041: INC305076
- kand-044: INC305513
- kand-059: INC286325

### 3.3 Hvad det betyder for scorerne

`datasaet.py` skriver alle 288 id'er i `relevant_doc_ids`. En variant tæller derfor som en kernesag. Med definitionerne i `koer_soegning.scor()` betyder det for de 9 spørgsmål:

- `hit_at_5`, `mrr` og `recall_loft_at_5` bliver lettere at opnå, fordi der er flere sager at ramme.
- `recall_at_5` og `recall_at_20` bliver sværere, fordi nævneren vokser. Det højest mulige gennemsnit for `recall_at_5` over de 56 spørgsmål er 0,88 med alle id'er og 0,93 med kun kernesager. 18 spørgsmål har flere end 5 relevante sager med alle id'er, 12 med kun kernesager.

| Spørgsmål | Relevante i alt | Heraf kernesager | Loft for `recall_at_5`: alle → kun kerne | Side i udkastet |
| --- | --- | --- | --- | --- |
| kand-002 | 5 | 4 | 1,00 → 1,00 | test |
| kand-010 | 18 | 5 | 0,28 → 1,00 | test |
| kand-012 | 14 | 1 | 0,36 → 1,00 | test |
| kand-017 | 7 | 1 | 0,71 → 1,00 | dev |
| kand-032 | 7 | 1 | 0,71 → 1,00 | test |
| kand-040 | 15 | 10 | 0,33 → 0,50 | dev |
| kand-042 | 3 | 2 | 1,00 → 1,00 | test |
| kand-047 | 7 | 1 | 0,71 → 1,00 | dev |
| kand-060 | 8 | 3 | 0,62 → 1,00 | dev |

*Forslag:* Skriv graden i datasættet (`relevance_grades` i håndbogens bilag A, fx 2 for kernesager og 1 for resten), og regn de binære scorere på kernesagerne. Eller kør `koer_soegning` på begge udgaver. Ændrer rækkefølgen mellem søgemetoderne sig ikke, er valget uden betydning for konklusionen.

### 3.4 De fire `refuse` er to slags, og noterne har faste indledninger

`datasaet.py` lægger alle fire `refuse` i `edge_case/unanswerable` med scoreren `refusal`. De er to forskellige ting:

- **Hul i videnbasen** (kand-043 og kand-058): Spørgsmålet er klart, men ingen sag dækker det. Systemet bør sige, at det ikke ved det.
- **For vagt eller tvetydigt** (kand-030 og kand-057): Systemet bør spørge ind.

Håndbogen kræver, at hver underkategori siger, hvad systemet skal gøre, og mindst 3 cases pr. underkategori. Deles de fire, er der 2 i hver, og de to huller er samme spørgsmål. Der mangler altså cases af begge slags.

30 af de 60 spørgsmål har en note. Noterne ligger i `kandidater.claude_note` og i `notes` i udkastet. Disse indledninger kan bruges direkte til taksonomien:

| Noten begynder med | Betydning | Spørgsmål |
| --- | --- | --- |
| `Hul i videnbasen` | Spørgsmålet er klart, men ingen sag dækker det | kand-043, kand-058 |
| `For vagt` | Teksten alene afgør ikke, hvad problemet er | kand-030 |
| `Tvetydigt` | Teksten passer på flere forskellige problemer | kand-057 |
| `Vagt formuleret` | Besvaret, men spørgsmålet kan også dække andre årsager | kand-011 |
| `Ikke en IT-sag` | Løn eller bygning; besvaret med henvisningssager | kand-002, kand-017, kand-032, kand-047 |
| `Ingen sag om` | Systemet i spørgsmålet findes ikke i videnbasen; sagerne gælder samme fejl i andre systemer | kand-005, kand-035, kand-050 |

De øvrige noter forklarer i fri tekst, hvilke nærliggende sager der er valgt fra og hvorfor.

---

## 4. Øvrige observationer

- **Samme facit på begge sider af dev/test.** `grupper()` i `datasaet.py` holder kun spørgsmål sammen, når teksterne ligner hinanden (cosinus ≥ 0,85). Spørgsmål med samme facit, men anden ordlyd eller andet sprog, kan havne på hver sin side. I udkastet:
  - kand-001 (test) og kand-016 (test): samme 8 sager
  - kand-007 (test) og kand-044 (dev): samme 6 sager
  - kand-009 (dev) og kand-039 (test): samme 4 sager
  - kand-017 (dev), kand-032 (test) og kand-047 (dev): samme 7 sager
  - kand-021 (test) og kand-036 (test): samme 4 sager
  - kand-031 (dev) og kand-046 (dev): samme 4 sager
  - kand-010 (test) deler 15 sager med kand-040 (dev) og 8 med kand-060 (dev). kand-040 og kand-060 deler 5.

  *Forslag:* Hold også spørgsmål sammen, når de deler facit-sager. Det betyder også, at der er færre uafhængige observationer end 56, når konfidensintervallerne læses.
- **Lette spørgsmål.** 12 spørgsmål har en relevant sag med præcis samme problemtekst som spørgsmålet (efter normalisering): kand-003, kand-010, kand-012, kand-013, kand-022, kand-027, kand-028, kand-037, kand-040, kand-041, kand-052 og kand-055. Dem finder enhver søgning. Det kan bruges som en sværhedsgrad, når resultaterne læses.
- **Hilsner og standardtekst, som `rens()` ikke fjerner.** I de 706 sager står "Med venlig hilsen" i 24, "Tak for din henvendelse" i 24 og telefonnummeret "7070 1234" i 28, og 37 beskedtekster begynder med "Kære/Hi/Hej <navn>". `SIGNATUR` kender "venlig hilsen" i starten af et afsnit, men ikke "Med venlig hilsen". Fordi teksten så ikke er præcis ens, rammer `MAKS_SAMME_LOESNING` heller ikke: 12 grupper på 4 eller 5 sager har samme løsning, når man ser bort fra hilsen og standardtekst. En ændring her er ikke afprøvet og kan flytte, hvilke sager der beholdes.

---

## 5. Sådan er det efterprøvet

**Versioner, jeg har regnet på**

| Fil | Størrelse | sha256 |
| --- | --- | --- |
| `evals/claude/svar-del-1.jsonl` | 21.132 bytes | `9f91de30ec1c5215a4c64037a8f7bfc6474f5ae153d0c55508c75ee2451b7685` |
| `evals/claude/svar-del-2.jsonl` | 16.436 bytes | `ea6ecb67b2be2285425ee7bb2ef22e5a1e250dcecce801e119f8d6b1d2272578` |
| `evals/claude/svar-del-3.jsonl` | 14.945 bytes | `aad7cbbd8f80192b57e1daffeca343a4bbe7c088b1938b99e72420f1415bb47a` |
| `evals/datasaet/helpdesk-udkast.jsonl` | 43.492 bytes | begynder med `b47ca2a59a7d` (de 12 tegn, `koer_soegning` gemmer som `datasaet_sha256`) |
| `evals/claude/de-706-sager.csv` | 199.603 bytes | begynder med `e3644d76af27` |
| `evals/claude/prompt.md` | 4.902 bytes | begynder med `4b8228106a5f` |

**Kontrolleret med script**

- Alle tal og sagsid-lister i denne fil er regnet ud af svarfilerne, videnbasen, udkastet og de rå sager, og hvert sagsid og kand-id i teksten er slået op.
- Kildesagerne har jeg fra min genskabelse af `vaelg()`, som giver præcis de 60 spørgsmål. De bør svare til `kandidater.kilde_sagsid`.
- De 26 sager: fundet med mønstre og derefter læst én for én. Bagefter har jeg gennemgået alle sager med en samlet løsningstekst på højst 9 ord og søgt efter andre ikke-svar (afventer, vender tilbage, send screenshot og lignende). Det gav ikke flere end grænsetilfældene i 2.5.
- Facit mod kildesagerne: Alle beholdte sager med præcis samme problemtekst som et spørgsmål står i facit for det spørgsmål. For de to spørgsmål, hvis kildesag er sorteret fra som "Samme løsning findes allerede i 3 sager", står alle tre navngivne sager i facit. Tre spørgsmål har sager med samme løsningstekst som en facit-sag, som ikke selv er med. Alle er bevidste fravalg: oplader og adapter har begge "Udleveret fra lager." (kand-003 og kand-018), og DocuSign-sagerne, hvor brugeren har klikket (kand-012).

**Ikke kontrolleret**

- Jeg har ikke adgang til databasen eller backenden. Hvordan søgningen faktisk rangerer sagerne i 2.4, og om brugeren har mærket noget i Gennemgang, ved jeg ikke.
- Regelforslaget i 2.3 er kørt i min genskabelse, ikke i det rigtige system.
- Der kan findes ikke-svar med en anden ordlyd i længere tekster, som min gennemgang ikke har fanget.

**Uafhængighed:** De rå sager og `frasorteret.csv` har jeg først læst, efter at facit var skrevet og importeret. Facit er ikke ændret bagefter. Testscriptene ligger kun i min egen arbejdsmappe. Sig til brugeren, hvis de skal lægges i projektet.
