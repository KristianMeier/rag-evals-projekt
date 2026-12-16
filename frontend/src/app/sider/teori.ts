import { httpResource } from '@angular/common/http';
import { Component, computed } from '@angular/core';
import { RouterLink } from '@angular/router';
import { EvalKoersel } from '../api';
import { facitUdkast, score, scoreFarve } from '../format';

/** Én måling på siden. "scorer" er navnet i eval-kørslerne, så siden kan vise den nyeste score. */
interface Metrik {
  id: string;
  navn: string;
  del: 'Søgning' | 'Svar' | 'Adfærd';
  spoergsmaal: string;
  formel: string;
  sammenligner: string;
  facit: boolean;
  maales: string;
  god: string;
  eksempel: string;
  bedre: string[];
  scorer: string[];
  triade?: string;
}

const METRIKKER: Metrik[] = [
  {
    id: 'recall',
    navn: 'Recall@K',
    del: 'Søgning',
    spoergsmaal: 'Fandt søgningen de rigtige sager?',
    formel: 'relevante sager i top-K ÷ alle relevante sager i facit',
    sammenligner: 'facit',
    facit: true,
    maales: 'kode mod golden dataset',
    god: '0,80–0,90 (over 0,90 i kritiske domæner)',
    eksempel: 'Facit har 4 relevante sager. 3 af dem er blandt de 5 første: 3 ÷ 4 = 0,75.',
    bedre: ['hybrid søgning (vektor + nøgleord)', 'hent flere i første trin (højere K) og brug en reranker', 'bedre chunk-størrelse og overlap'],
    scorer: ['recall_at_5'],
  },
  {
    id: 'context',
    navn: 'Context Relevance',
    del: 'Søgning',
    triade: 'Ben 1',
    spoergsmaal: 'Er det, søgningen hentede, relevant for spørgsmålet?',
    formel: 'relevante chunks i top-K ÷ K',
    sammenligner: 'spørgsmålet',
    facit: false,
    maales: 'LLM-dommer (eller Precision@K mod facit)',
    god: '0,80–0,90',
    eksempel: '5 sager hentet. Dommeren kalder 4 relevante og 1 støj: 4 ÷ 5 = 0,80.',
    bedre: ['reranker til at filtrere støj fra', 'lavere K (hent færre)', 'mindre og mere fokuserede chunks', 'query rewriting'],
    scorer: ['context_relevance', 'precision_at_5'],
  },
  {
    id: 'faithfulness',
    navn: 'Faithfulness',
    del: 'Svar',
    triade: 'Ben 2',
    spoergsmaal: 'Holder svaret sig til kilderne, eller har modellen fundet på noget?',
    formel: 'støttede påstande ÷ alle påstande i svaret',
    sammenligner: 'de hentede kilder',
    facit: false,
    maales: 'LLM-dommer, ja/nej pr. påstand',
    god: '0,90–0,95 (0,98+ i kritiske domæner)',
    eksempel: 'Svaret har 5 påstande. 4 står i kilderne: 4 ÷ 5 = 0,80.',
    bedre: ['stram prompt: svar kun ud fra kilderne', 'kildehenvisning på hver påstand', 'lav temperatur'],
    scorer: ['faithfulness'],
  },
  {
    id: 'relevance',
    navn: 'Answer Relevance',
    del: 'Svar',
    triade: 'Ben 3',
    spoergsmaal: 'Svarer det på det, der blev spurgt om?',
    formel: '(dommerens karakter 1–5 − 1) ÷ 4',
    sammenligner: 'spørgsmålet',
    facit: false,
    maales: 'LLM-dommer, karakter på en skala med beskrevne trin',
    god: '0,85–0,95',
    eksempel: 'Dommeren giver 4 ud af 5: (4 − 1) ÷ 4 = 0,75.',
    bedre: ['prompt om at svare direkte og kort', 'query rewriting, så hensigten er tydelig'],
    scorer: ['answer_relevance'],
  },
  {
    id: 'correctness',
    navn: 'Answer Correctness',
    del: 'Svar',
    spoergsmaal: 'Er svaret rigtigt?',
    formel: 'rigtige nøglefakta ÷ (nøglefakta i facit + forkerte fakta i svaret)',
    sammenligner: 'facit (referencesvar eller nøglefakta)',
    facit: true,
    maales: 'LLM-dommer mod golden dataset, facit lavet af et menneske',
    god: 'ca. 0,90 (tommelfingerregel)',
    eksempel: 'Facit har 3 nøglefakta. Svaret har 2 af dem og ingen forkerte: 2 ÷ 3 = 0,67.',
    bedre: ['bedre recall, så de rigtige sager er med', 'opdaterede dokumenter og versioner', 'bedre prompt'],
    scorer: ['answer_correctness'],
  },
  {
    id: 'refusal',
    navn: 'Refusal Accuracy',
    del: 'Adfærd',
    spoergsmaal: 'Svarede systemet, når det skulle, og sagde det nej, når det skulle?',
    formel: 'spørgsmål med rigtig adfærd (svar / nej / spørg ind) ÷ alle spørgsmål',
    sammenligner: 'facit (feltet behavior)',
    facit: true,
    maales: 'kode eller LLM-dommer mod golden dataset',
    god: 'ca. 0,95 (tommelfingerregel)',
    eksempel: '20 spørgsmål. Systemet gjorde det rigtige i 18: 18 ÷ 20 = 0,90.',
    bedre: ['regel i prompten: sig nej, når kilderne ikke dækker spørgsmålet', 'tærskel på søgescoren', 'flere nej-spørgsmål i datasættet'],
    scorer: ['refusal_accuracy'],
  },
];

@Component({
  selector: 'app-teori',
  imports: [RouterLink],
  template: `
    <h1>Teori: sådan måler man en RAG-løsning</h1>
    <p class="indledning">
      En RAG-løsning har to dele: en <strong>søgning</strong>, der finder tekster, og en <strong>sprogmodel</strong>, der svarer
      ud fra dem. Hver del kan fejle for sig, så de måles hver for sig. Siden forklarer de seks målinger, hvordan tallet regnes
      ud, og hvor dette projekt står lige nu.
    </p>

    <nav class="indhold">
      <a href="#oversigt">Oversigt</a>
      @for (m of metrikker; track m.id) { <a [href]="'#' + m.id">{{ m.navn }}</a> }
      <a href="#forveksling">Relevance mod correctness</a>
      <a href="#nej">At kunne sige nej</a>
      <a href="#dommer">Dommeren</a>
      <a href="#datasaet">Dev og test</a>
      <a href="#vigtigst">Hvad er vigtigst?</a>
    </nav>

    <h2>Hvor i løsningen måles det?</h2>
    <div class="flow">
      <div class="flow-trin"><div class="flow-navn">Spørgsmål</div></div>
      <div class="pil">→</div>
      <div class="flow-trin soeg">
        <div class="flow-navn">Søgning</div>
        <div class="flow-maal">Recall@K · Context Relevance</div>
      </div>
      <div class="pil">→</div>
      <div class="flow-trin svar">
        <div class="flow-navn">Svar</div>
        <div class="flow-maal">Faithfulness · Answer Relevance · Answer Correctness</div>
      </div>
      <div class="flow-trin adfaerd">
        <div class="flow-navn">Hele forløbet</div>
        <div class="flow-maal">Refusal Accuracy: svar, sig nej eller spørg ind</div>
      </div>
    </div>
    <p class="lille daempet">
      <strong>RAG-triaden</strong> er de tre målinger, der ikke kræver facit: Context Relevance, Faithfulness og Answer Relevance.
      De kan derfor også måles på rigtige brugerspørgsmål i drift.
    </p>

    <h2 id="oversigt">Oversigt</h2>
    <p class="lille daempet">Hver formel regnes pr. spørgsmål. Den samlede score er gennemsnittet over alle spørgsmål i datasættet.</p>
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr><th>Måling</th><th>Spørgsmålet den stiller</th><th>Formel</th><th>Sammenligner med</th><th>Facit?</th><th>God score</th><th class="tal">Projektet nu</th></tr>
        </thead>
        <tbody>
          @for (m of metrikker; track m.id) {
            <tr>
              <td><a [href]="'#' + m.id"><strong>{{ m.navn }}</strong></a>@if (m.triade) { <div class="daempet lille">Triaden: {{ m.triade }}</div> }</td>
              <td>{{ m.spoergsmaal }}</td>
              <td class="formel-celle">{{ m.formel }}</td>
              <td>{{ m.sammenligner }}</td>
              <td>@if (m.facit) { <span class="maerke">ja</span> } @else { <span class="daempet">nej</span> }</td>
              <td class="lille">{{ m.god }}</td>
              <td class="tal" [style.background]="farve(nu(m)?.score)">{{ nu(m) ? score(nu(m)!.score) : 'ikke målt' }}@if (nu(m)?.udkast) { <div class="lille">{{ nu(m)!.udkast }}</div> }</td>
            </tr>
          }
        </tbody>
      </table>
    </div>

    @for (m of metrikker; track m.id) {
      <section class="kort metrik" [id]="m.id">
        <div class="metrik-top">
          <div>
            <span class="maerke">{{ m.del }}</span>
            @if (m.triade) { <span class="maerke triade">RAG-triaden: {{ m.triade }}</span> }
            <h2>{{ m.navn }}</h2>
            <p class="spoergsmaal">{{ m.spoergsmaal }}</p>
          </div>
          <div class="din-score">
            @if (nu(m); as n) {
              <div class="tal" [style.color]="'var(--tekst)'">{{ score(n.score) }}</div>
              <div class="lille daempet">
                @if (n.udkast) { <span class="maerke koerer" title="Facit er skrevet af Claude og ikke godkendt af et menneske">{{ n.udkast }}</span><br /> }
                {{ n.scorer }}, <a [routerLink]="['/evals', n.koersel.id]">kørsel #{{ n.koersel.id }}</a>
                @if (n.nedre != null) { <br />95 %: {{ score(n.nedre) }}–{{ score(n.oevre) }} }
              </div>
            } @else {
              <div class="tal daempet">–</div>
              <div class="lille daempet">ikke målt endnu</div>
            }
          </div>
        </div>
        <div class="formel">{{ m.formel }}</div>
        <div class="gitter">
          <div><h3>Eksempel</h3><p>{{ m.eksempel }}</p></div>
          <div><h3>Sådan måles det</h3><p>{{ m.maales }}. Sammenligner med {{ m.sammenligner }}.@if (m.facit) { Kræver facit. } @else { Kræver ikke facit. }</p></div>
          <div><h3>Sådan bliver den bedre</h3><ul>@for (b of m.bedre; track b) { <li>{{ b }}</li> }</ul></div>
          <div><h3>God score</h3><p>{{ m.god }}</p></div>
        </div>
        @if (m.id === 'faithfulness') {
          <p class="note">Faithfulness må aldrig stå alene: et svar, der næsten intet siger, får høj faithfulness, fordi der intet er at
          tage fejl af. Derfor tæller projektet også antallet af støttede påstande pr. svar.</p>
        }
        @if (m.id === 'context') {
          <p class="note">Precision@5 er samme idé målt mod facit i stedet for en dommer. Den bliver lav, når et spørgsmål kun har
          få relevante sager, for så giver 5 hentede altid noget støj.</p>
        }
        @if (m.id === 'refusal') {
          <p class="note">Måles på to slags spørgsmål: dem med et svar i videnbasen (systemet skal svare) og dem uden (systemet skal
          sige fra eller spørge ind). Kørslerne med svar-spørgsmål og kørslen med nej-spørgsmål ligger hver for sig på Evals-siden.
          Den farligste fejl er at svare, når man skulle sige nej. Den fandt testen: "Hvad er hovedstaden i Australien?" blev
          besvaret med almen viden i stedet for et nej.</p>
        }
        @if (m.id === 'relevance') {
          <p class="note">Ligger i loftet her: dommeren gav alle svar karakter 5. At den godt kan give 1, er testet med svar, der
          handler om noget andet. En måling, der altid giver fuld score, kan ikke skelne mellem to opsætninger, men den kan fange
          et fald.</p>
        }
        @if (m.id === 'correctness') {
          <p class="note">Den simple formel "nøglefakta i svaret ÷ nøglefakta i facit" straffer ikke opdigtede fakta. Derfor lægges
          forkerte fakta til i nævneren: 3 rigtige og 1 forkert giver 3 ÷ (3 + 1) = 0,75.</p>
        }
      </section>
    }

    <h2 id="forveksling">Answer Relevance eller Answer Correctness?</h2>
    <div class="kort">
      <p><strong>R</strong>elevance = <strong>R</strong>ammer det spørgsmålet? &nbsp;·&nbsp; <strong>C</strong>orrectness = <strong>C</strong>hecket mod facit.</p>
      <p>Spørgsmål: <em>"Hvordan nulstiller jeg mit password?"</em></p>
      <div class="tabel-ramme">
        <table>
          <thead><tr><th>Svar</th><th>Relevant?</th><th>Korrekt?</th></tr></thead>
          <tbody>
            <tr><td>"Gå til selvbetjeningsportalen og klik 'Glemt password'." (og det er rigtigt)</td><td>✅</td><td>✅</td></tr>
            <tr><td>"Ring til din bank og bed dem nulstille det."</td><td>✅ handler om password</td><td>❌ forkert fremgangsmåde</td></tr>
            <tr><td>"Du kan få adgang til delte postkasser via IT."</td><td>❌ handler om noget andet</td><td class="daempet">ligegyldigt</td></tr>
          </tbody>
        </table>
      </div>
      <p class="lille">Et svar kan være helt på emnet og alligevel forkert. Derfor har man brug for begge.</p>
    </div>

    <h2 id="nej">Hvorfor faithfulness ikke fanger et nej</h2>
    <div class="kort">
      <ul>
        <li><strong>Et nej har ingen påstande.</strong> "Det ved jeg ikke, kontakt IT" har intet at bedømme, så faithfulness får ingen score.</li>
        <li><strong>For mange nej ser godt ud.</strong> Siger systemet nej, selv om svaret stod i kilderne, falder faithfulness ikke. Men brugeren fik ingen hjælp.</li>
        <li><strong>Trofast mod de forkerte kilder ser også godt ud.</strong> Ligner de hentede sager, men handler om noget andet, kan svaret være helt trofast og alligevel burde have været et nej.</li>
      </ul>
      <p>Derfor måles adfærd for sig mod facit. De to fejltyper tælles hver for sig, fordi de koster forskelligt:</p>
      <div class="tabel-ramme matrix">
        <table>
          <thead><tr><th></th><th>Systemet svarede</th><th>Systemet sagde nej</th></tr></thead>
          <tbody>
            <tr><th>Facit: skal svare</th><td class="rigtig">✅ rigtigt</td><td class="forkert">❌ for forsigtigt</td></tr>
            <tr><th>Facit: skal sige nej</th><td class="forkert farlig">❌ gættede (det farlige)</td><td class="rigtig">✅ rigtigt</td></tr>
          </tbody>
        </table>
      </div>
      <p class="lille">I en kvalitetsproces er et gæt værre end et unødigt nej. Men et system, der altid siger nej, er ubrugeligt.</p>
    </div>

    <h2 id="dommer">LLM-dommeren</h2>
    <div class="kort">
      <p>
        En <strong>LLM-dommer</strong> er en anden sprogmodel, der bedømmer svarene. I dette projekt er det Gemma 4, en anden
        modelfamilie end svarmodellen, så den ikke foretrækker sin egen stil.
      </p>
      <h3>Ja/nej eller en kort skala, ikke decimaltal</h3>
      <p>
        Sprogmodeller er dårlige til at skelne mellem 0,6 og 0,7, og samme dommer giver let forskellige tal hver gang. Derfor
        svarer dommeren ja/nej eller giver en karakter på en kort skala med beskrevne trin, og tallet regnes ud bagefter.
      </p>
      <div class="tabel-ramme smal">
        <table>
          <thead><tr><th>Karakter</th><th>Betydning</th><th class="tal">(karakter − 1) ÷ 4</th></tr></thead>
          <tbody>
            <tr><td>5</td><td>besvarer spørgsmålet direkte og fuldt ud</td><td class="tal">1,00</td></tr>
            <tr><td>4</td><td></td><td class="tal">0,75</td></tr>
            <tr><td>3</td><td>besvarer det delvist eller med meget udenom</td><td class="tal">0,50</td></tr>
            <tr><td>2</td><td></td><td class="tal">0,25</td></tr>
            <tr><td>1</td><td>besvarer ikke spørgsmålet</td><td class="tal">0,00</td></tr>
          </tbody>
        </table>
      </div>
      <h3 style="margin-top: 1rem">Kalibrering: kan man stole på dommeren?</h3>
      <ol>
        <li><strong>Udtræk</strong> ca. 100 påstande, både nogle dommeren godkendte og nogle den afviste.</li>
        <li><strong>Vurder dem blindt</strong>: et menneske afgør hver påstand uden at se dommerens svar.</li>
        <li><strong>Sammenlign</strong> med Cohen's kappa, som trækker den enighed fra, der ville opstå ved held. 0,6–0,8 er godt. Se også retningen: er dommeren for streng eller for blød?</li>
        <li><strong>Ret og mål igen</strong> på nye påstande, hvis enigheden er for lav.</li>
      </ol>
      <p class="lille">
        Uden kalibrering kan tallene sammenligne to opsætninger, for dommeren tager fejl på samme måde for begge. Men det
        absolutte tal er usikkert: "dommeren vurderede 75 % som støttede", ikke "75 % er rigtige".
      </p>
    </div>

    <h2 id="datasaet">Golden dataset: dev og test</h2>
    <div class="kort">
      <div class="gitter to">
        <div>
          <h3>Dev: mens man udvikler</h3>
          <p>Køres igen og igen, når prompt, søgning eller model ændres. Fejlene her bruges til at forbedre systemet, så dev-tallet bliver for pænt.</p>
        </div>
        <div>
          <h3>Test: til sidst, én gang</h3>
          <p>Gemmes, til man er færdig. Spørgsmål, systemet aldrig er tilpasset til, giver det ærlige tal. Ændrer man noget efter at have set test-tallet, er test også brugt.</p>
        </div>
      </div>
      <p class="lille">
        Man lægger ikke dev og test sammen, men rapporterer begge. Er test meget lavere end dev, har man tilpasset sig for meget
        til dev. Med få spørgsmål er usikkerheden stor, så tallene vises med et 95 %-konfidensinterval.
      </p>
    </div>

    <h2 id="vigtigst">Hvilken måling er vigtigst?</h2>
    <div class="kort">
      <ul>
        <li><strong>Recall er flaskehalsen.</strong> Finder søgningen ikke den rigtige sag, kan intet senere trin redde svaret.</li>
        <li><strong>Faithfulness er vigtigst i et reguleret domæne.</strong> Et sikkert lydende, forkert svar er det farligste.</li>
        <li><strong>Men aldrig alene.</strong> Faithfulness skal måles sammen med answer relevance, ellers vinder et svar, der intet siger.</li>
        <li><strong>Endnu vigtigere: korrekthed og at kunne sige nej.</strong> Triaden måler ikke, om svaret er rigtigt. Et svar kan være trofast mod en forældet procedure. Derfor gemmer projektet dokumentversionen ved hver søgning.</li>
      </ul>
    </div>

    @if (koersler.error()) { <div class="fejlboks">Kunne ikke hente eval-kørslerne, så projektets tal mangler.</div> }
  `,
  styles: `
    :host { display: block; max-width: 1000px; }
    .indledning { line-height: 1.6; max-width: 760px; }
    nav.indhold { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 1rem 0 0.5rem; }
    nav.indhold a { font-size: 0.85rem; padding: 0.2rem 0.6rem; border: 1px solid var(--linje); border-radius: 999px; background: var(--kort); text-decoration: none; }
    nav.indhold a:hover { border-color: var(--accent); }
    section, h2[id] { scroll-margin-top: 70px; }

    .flow { display: flex; flex-wrap: wrap; align-items: stretch; gap: 0.5rem; }
    .flow-trin { background: var(--kort); border: 1px solid var(--linje); border-radius: 8px; padding: 0.6rem 0.9rem; min-width: 110px; }
    .flow-trin.soeg { border-left: 4px solid #2f5bd3; }
    .flow-trin.svar { border-left: 4px solid #1f7a4d; }
    .flow-trin.adfaerd { border-left: 4px solid #9a6700; flex-basis: 100%; }
    .flow-navn { font-weight: 700; }
    .flow-maal { font-size: 0.85rem; color: var(--daempet); margin-top: 0.2rem; }
    .pil { align-self: center; color: var(--daempet); font-size: 1.2rem; }

    .formel-celle { font-family: var(--mono); font-size: 0.8rem; }
    .metrik { margin-top: 1.25rem; }
    .metrik h2 { margin: 0.5rem 0 0.25rem; }
    .metrik-top { display: flex; justify-content: space-between; gap: 1rem; align-items: flex-start; }
    .spoergsmaal { margin: 0; font-size: 1.05rem; color: var(--daempet); }
    .maerke.triade { color: var(--accent); background: #e8eefc; border-color: #d3defb; margin-left: 0.3rem; }
    .din-score { text-align: right; min-width: 150px; }
    .din-score .tal { font-size: 2rem; font-weight: 700; line-height: 1.1; }
    .formel { font-family: var(--mono); font-size: 1rem; background: var(--flade); border: 1px solid var(--linje); border-radius: 6px; padding: 0.6rem 0.9rem; margin: 0.9rem 0; }
    .gitter { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 1rem; }
    .gitter.to { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
    .gitter p, .gitter ul { margin: 0; line-height: 1.5; }
    .gitter ul { padding-left: 1.1rem; }
    .note { background: #fff8e6; border: 1px solid #f0dca0; border-radius: 6px; padding: 0.6rem 0.9rem; margin: 1rem 0 0; line-height: 1.5; }
    .kort ul, .kort ol { line-height: 1.6; }
    .tabel-ramme.smal { max-width: 560px; }
    .matrix { max-width: 560px; margin: 0.5rem 0; }
    .matrix th { text-transform: none; letter-spacing: 0; font-size: 0.85rem; }
    .matrix td.rigtig { background: #e7f5ee; }
    .matrix td.forkert { background: #fdecea; }
    .matrix td.farlig { font-weight: 700; }
  `,
})
export class TeoriSide {
  koersler = httpResource<EvalKoersel[]>(() => '/api/eval/koersler');
  protected readonly metrikker = METRIKKER;
  protected readonly score = score;
  protected readonly farve = scoreFarve;

  /** For hver scorer: den nyeste færdige kørsel på dev med hybrid + reranker, ellers den nyeste færdige kørsel. */
  private nyeste = computed(() => {
    const resultat = new Map<string, { koersel: EvalKoersel; score: number; nedre?: number; oevre?: number }>();
    const faerdige = (this.koersler.value() ?? []).filter((k) => k.status === 'faerdig' && k.konfiguration?.['split'] !== 'test');
    const standard = (k: EvalKoersel) => k.konfiguration?.['soegemetode'] === 'hybrid' && !!k.konfiguration?.['reranker'];
    for (const k of [...faerdige.filter(standard), ...faerdige.filter((k) => !standard(k))]) {
      for (const [navn, s] of Object.entries(k.scores ?? {})) {
        // En kørsel med kun nej-spørgsmål siger kun noget om adfærden, ikke om søgning og svar
        if (k.konfiguration?.['adfaerd'] === 'nej' && navn !== 'refusal_accuracy') continue;
        if (!resultat.has(navn) && s.gennemsnit != null) resultat.set(navn, { koersel: k, score: s.gennemsnit, nedre: s.nedre, oevre: s.oevre });
      }
    }
    return resultat;
  });

  /** Den første af målingens scorere, der er målt. Context Relevance viser fx Precision@5, indtil dommeren er bygget. */
  nu(m: Metrik) {
    for (const s of m.scorer) {
      const n = this.nyeste().get(s);
      if (n) return { ...n, scorer: s, udkast: facitUdkast(n.koersel.konfiguration, s) };
    }
    return null;
  }
}
