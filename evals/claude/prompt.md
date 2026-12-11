# Opgave: Find de help desk-sager, der løser hvert spørgsmål

Du hjælper med at lave facit til en evaluering af en søgemaskine til en IT-help desk. Facit skal være så komplet og korrekt som muligt. Det er vigtigere end at være hurtig.

Alle filer ligger i mappen `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\`.

## Filerne

**Læs:**
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\de-706-sager.csv`: videnbasen. Det er løste help desk-sager med kolonnerne `sagsid`, `kategori`, `emne` og `content`. `content` indeholder brugerens problem og IT's løsning. Filen er en almindelig CSV (komma, UTF-8), og felterne kan indeholde linjeskift.
- `C:\Users\kmia\Documents\Kristian\rag-projekt\evals\claude\spoergsmaal-del-1-af-3.csv`, `...-del-2-af-3.csv` og `...-del-3-af-3.csv`: de 60 spørgsmål delt i tre bidder med kolonnerne `id`, `kategori`, `emne` og `spoergsmaal`. Spørgsmålene er rigtige henvendelser fra medarbejdere og ligger *ikke* i videnbasen. `kategori` og `emne` er sat af den, der oprettede sagen, og kan være forkerte.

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
- En sag, der kun dækker en *del* af løsningen, er relevant, hvis supporteren ville have brug for den. Skriv i begrundelsen, hvad den dækker.
- Spørgsmålets konkrete detaljer kan afvige: et andet navn, et andet system eller en anden dato. Det er relevant, hvis løsningen er den samme. Det er ikke relevant, hvis forskellen ændrer løsningen.
- Sorter de relevante sager med den mest brugbare først.

**Hvis ingen sag løser problemet**, svarer du med `"behavior": "refuse"` og en tom liste. Det er et helt gyldigt og vigtigt svar. Opfind aldrig et svar, og tag ikke en sag med, som kun "næsten" passer.

**Noter:** Skriv en kort note i `note`, når der er noget, et menneske bør vide. Fx:
- Spørgsmålet burde kunne besvares, men videnbasen har ingen sag om det (et hul i videnbasen).
- Spørgsmålet er tvetydigt eller handler om flere problemer.
- Det ikke er en IT-sag (fx løn, kantine eller bygning).

Ellers lader du `note` være en tom streng.

## Svarformat (vigtigt)

Hver svarfil er JSONL: **én JSON-linje pr. spørgsmål** i samme rækkefølge som i spørgsmålsfilen, kodet som UTF-8. Filen indeholder kun JSON-linjerne: ingen overskrifter, ingen kodeblok-markeringer og ingen anden tekst. Hver linje skal have præcis disse felter:

```
{"id": "kand-001", "behavior": "answer", "relevante": [{"sagsid": "INC240583", "begrundelse": "Samme problem: ..."}, {"sagsid": "INC244238", "begrundelse": "..."}], "note": ""}
{"id": "kand-002", "behavior": "refuse", "relevante": [], "note": "Lønspørgsmål. Ikke en IT-sag; ingen sag i videnbasen."}
```

- `id`: præcis som i spørgsmålsfilen
- `behavior`: `"answer"`, hvis mindst én sag er relevant, ellers `"refuse"`
- `relevante`: listen over relevante sager. Ved `"refuse"` skal den være tom
  - `sagsid`: skal findes i de-706-sager.csv. Skriv det præcist, og opfind aldrig et sagsid
  - `begrundelse`: én kort sætning på dansk om, hvorfor sagen løser problemet
- `note`: kort tekst eller `""`

## Tjek før du er færdig

Kontrollér hver svarfil, gerne med et lille script:
1. Der er præcis én linje for hvert id i den tilhørende spørgsmålsfil, hverken flere eller færre.
2. Hvert `sagsid` findes i de-706-sager.csv.
3. Hver linje er gyldig JSON med præcis felterne ovenfor.
4. `refuse` har altid en tom liste, og `answer` har altid mindst én sag.

Slut med en kort opsummering: hvor mange spørgsmål du besvarede, hvor mange der fik `refuse`, og hvilke spørgsmål du var mest i tvivl om.
