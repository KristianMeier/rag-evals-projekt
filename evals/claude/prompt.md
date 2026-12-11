# Opgave: Find de help desk-sager, der løser hvert spørgsmål

Du hjælper med at lave facit til en evaluering af en søgemaskine til en IT-help desk. Facit skal være så komplet og korrekt som muligt. Det er vigtigere end at være hurtig.

Alle filer ligger i mappen `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\`.

## Filerne

**Læs:**
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\de-706-sager.csv`: videnbasen. Det er løste help desk-sager med kolonnerne `sagsid`, `kategori`, `emne` og `content`. `content` indeholder brugerens problem og IT's løsning. Filen er en almindelig CSV (komma, UTF-8), og felterne kan indeholde linjeskift. (Tallet i filnavnet ligger fast, også når antallet af sager ændrer sig.)
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\spoergsmaal-del-1-af-3.csv`, `...-del-2-af-3.csv` og `...-del-3-af-3.csv`: de 60 spørgsmål delt i tre bidder med kolonnerne `id`, `kategori`, `emne` og `spoergsmaal`. Spørgsmålene er rigtige henvendelser fra medarbejdere og ligger *ikke* i videnbasen. `kategori` og `emne` er sat af den, der oprettede sagen, og kan være forkerte. **Søgemaskinen får kun teksten i `spoergsmaal`.** Brug derfor ikke emne og kategori til at gætte, hvad der menes.

**Skriv (én fil pr. bid):**
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\svar-del-1.jsonl`
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\svar-del-2.jsonl`
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\svar-del-3.jsonl`

Tag én bid ad gangen, og skriv svarfilen for den, før du går videre til den næste. Ret ikke i andre filer i mappen.

## Det skal du gøre

For hvert spørgsmål skal du finde **alle** sager i videnbasen, der løser det samme problem.

**En sag er relevant**, hvis en supporter kunne bruge sagens løsning direkte til at hjælpe den person, der stiller spørgsmålet. Den skal løse *det samme problem*, ikke bare handle om det samme emne.

- Mærk efter **betydning, ikke emne**. "Mistet telefon, kan ikke logge på" kan være løst under emnet "MFA", "Authenticator" eller "Ny telefon". En sag om "Outlook" er ikke relevant for et andet Outlook-problem.
- Find **alle**, ikke bare de bedste. Mange sager har samme løsning med forskellige ord. Kig i alle kategorier, ikke kun i spørgsmålets egen.
- Du må gerne bruge værktøjer (fx søgning i filen eller et script) til at finde kandidater. Afgørelsen om, hvorvidt en sag er relevant, skal du træffe ved at læse sagens `content`. Et ordmatch alene er ikke nok, og søgning på ord finder ikke sager, der bruger andre ord.
- Giv hver sag en **grad**:
  - `"samme"`: en kernesag. Den løser samme problem, og løsningen kan bruges direkte.
  - `"variant"`: samme slags løsning, men en anden situation. Fx ny telefon i stedet for mistet telefon, en anden phishing-mail, eller en henvisning til samme afdeling om noget andet.
  - `"delvis"`: dækker kun en del af det, supporteren skal gøre. Skriv i begrundelsen hvilken del.
- Er spørgsmålet ikke en IT-sag (fx løn eller bygning), er en sag en kernesag, hvis IT i sagen henviser **samme slags henvendelse** til den rette afdeling.
- En sag uden egentlig løsning (en henvisning til en anden sag, "virker efter genstart" eller kun et opklarende spørgsmål) er aldrig relevant, heller ikke når problemteksten er den samme som spørgsmålet.
- Spørgsmålene kan have påhængte standardsætninger, fx "Har vedhæftet screenshot". Se bort fra dem, når de ikke hænger sammen med problemet, og skriv det i noten.
- Spørgsmålets konkrete detaljer kan afvige: et andet navn, et andet system eller en anden dato. Det er relevant, hvis løsningen er den samme. Det er ikke relevant, hvis forskellen ændrer løsningen.
- Sorter de relevante sager med kernesagerne først og den mest brugbare øverst.

**Hvis ingen sag løser problemet**, svarer du med en tom liste og en af disse to. Begge er helt gyldige og vigtige svar. Opfind aldrig et svar.
- `"behavior": "refuse"`: spørgsmålet er klart, men videnbasen har ingen kernesag. Systemet skal sige, at det ikke ved det.
- `"behavior": "clarify"`: spørgsmålet er så vagt eller tvetydigt, at systemet skal spørge ind, før det kan svare.

**Noter:** Skriv en kort note i `note`, når der er noget, et menneske bør vide. Begynd med en af disse, når den passer:
- `Hul i videnbasen:` spørgsmålet er klart, men ingen sag dækker det
- `For vagt:` teksten afgør ikke, hvad problemet er
- `Tvetydigt:` teksten passer på flere forskellige problemer
- `Vagt formuleret:` besvaret, men spørgsmålet kan også dække andre årsager
- `Ikke en IT-sag:` fx løn, kantine eller bygning
- `Ingen sag om:` systemet i spørgsmålet findes ikke i videnbasen, og sagerne gælder samme fejl i andre systemer

Ellers lader du `note` være en tom streng.

## Svarformat (vigtigt)

Hver svarfil er JSONL: **én JSON-linje pr. spørgsmål** i samme rækkefølge som i spørgsmålsfilen, kodet som UTF-8. Filen indeholder kun JSON-linjerne: ingen overskrifter, ingen kodeblok-markeringer og ingen anden tekst. Hver linje skal have præcis disse felter:

```
{"id": "kand-XXX", "behavior": "answer", "relevante": [{"sagsid": "INC000001", "grad": "samme", "begrundelse": "..."}, {"sagsid": "INC000002", "grad": "variant", "begrundelse": "..."}], "note": ""}
{"id": "kand-YYY", "behavior": "refuse", "relevante": [], "note": "Hul i videnbasen: ..."}
```

Id'erne i eksemplet er opdigtede. Det viser kun formatet.

- `id`: præcis som i spørgsmålsfilen
- `behavior`: `"answer"`, hvis mindst én sag har graden `"samme"`, ellers `"refuse"` eller `"clarify"`
- `relevante`: listen over relevante sager. Ved `"refuse"` og `"clarify"` skal den være tom
  - `sagsid`: skal findes i de-706-sager.csv. Skriv det præcist, og opfind aldrig et sagsid
  - `grad`: `"samme"`, `"variant"` eller `"delvis"`
  - `begrundelse`: én kort sætning på dansk om, hvorfor sagen løser problemet
- `note`: kort tekst eller `""`

## Tjek før du er færdig

Kontrollér hver svarfil, gerne med et lille script:
1. Der er præcis én linje for hvert id i den tilhørende spørgsmålsfil, hverken flere eller færre.
2. Hvert `sagsid` findes i de-706-sager.csv.
3. Hver linje er gyldig JSON med præcis felterne ovenfor.
4. `refuse` og `clarify` har altid en tom liste, og `answer` har altid mindst én sag med graden `"samme"`.

Slut med en kort opsummering: hvor mange spørgsmål du besvarede, hvor mange der fik `refuse` eller `clarify`, og hvilke spørgsmål du var mest i tvivl om.
