import { HttpClient, httpResource } from '@angular/common/http';
import { Component, computed, DestroyRef, inject, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { KoeStatus } from '../api';
import { dollar, ONLINE_STATUS, score, scoreFarve, tid } from '../format';

/** Et begreb fra beskedkøer: hvad det er, og hvor det står i projektet. */
interface Begreb {
  id: string;
  navn: string;
  hvad: string;
  hvorfor: string;
  her: string;
  test?: string;
}

const BEGREBER: Begreb[] = [
  {
    id: 'event',
    navn: 'Event og publish/subscribe',
    hvad: 'Afsenderen fortæller, at noget er sket ("svar.givet"), og ved ikke, hvem der reagerer. Køen leverer eventet til dem, der abonnerer på det.',
    hvorfor: 'Løs kobling: en ny tjeneste (fx en der finder huller i dokumentationen) kan lytte på samme event, uden at chatten ændres.',
    her: 'RabbitMQ: topic exchange "rag" → kø "online-eval" bundet til emnet "svar.givet". Service Bus Basic har kun køer, så her sender afsenderen direkte til køen (Standard har topics).',
  },
  {
    id: 'claim-check',
    navn: 'Claim check',
    hvad: 'Beskeden indeholder kun en henvisning (trace-id), ikke selve data. Modtageren henter data i databasen.',
    hvorfor: 'Små beskeder, ingen persondata i køen, og modtageren læser altid den nyeste udgave. Service Bus Basic tillader højst 256 KB pr. besked.',
    her: 'Beskeden er {"trace_id": "…"}, og message_id er det samme trace-id.',
  },
  {
    id: 'holdbarhed',
    navn: 'Holdbarhed: publisher confirms og persistente beskeder',
    hvad: 'Afsenderen venter på, at køen bekræfter, at beskeden er gemt på disk. Kommer der ingen bekræftelse, er den ikke sendt.',
    hvorfor: 'Uden bekræftelse kan en besked forsvinde, hvis køen går ned lige efter afsendelsen, og ingen opdager det.',
    her: 'RabbitMQ: confirm_delivery, persistente beskeder og en quorum-kø (replikeret og gemt på disk). Service Bus: send_messages venter på kvittering.',
  },
  {
    id: 'idempotens',
    navn: 'At-least-once og idempotens',
    hvad: 'Køen lover, at en besked kommer mindst én gang, ikke præcis én gang. Går workeren ned, efter den har bedømt, men før den har kvitteret, kommer beskeden igen.',
    hvorfor: 'Modtageren skal være idempotent: samme besked to gange må ikke give to resultater (her: to dommerkald og dobbelt pris).',
    her: 'Workeren slår trace-id op i online_evals. Er svaret allerede bedømt, tæller den en dublet og springer over.',
    test: 'Samme event sendt to gange: én score, dubletter = 2, ingen ekstra pris.',
  },
  {
    id: 'retry',
    navn: 'Retries med exponential backoff',
    hvad: 'Fejler behandlingen (fx 429 fra modellen eller timeout), lægges beskeden tilbage og prøves igen, med længere pause for hvert forsøg: 2, 4, 8, 16 sek.',
    hvorfor: 'Midlertidige fejl går over af sig selv. Længere pauser giver en overbelastet tjeneste tid til at komme sig, i stedet for at hamre løs på den.',
    her: 'Workeren tæller forsøg med x-acquired-count (RabbitMQ) eller delivery_count (Service Bus). Dommeren selv prøver kun én gang, så der ikke prøves igen to steder.',
    test: 'Tvungen fejl: forsøg 1-4 med pauserne 2, 4, 8 og 16 sek.',
  },
  {
    id: 'dlq',
    navn: 'Dead-letter-kø og redrive',
    hvad: 'En besked, der bliver ved med at fejle (en "poison message"), flyttes til en dead-letter-kø efter 5 forsøg. Redrive flytter den tilbage, når fejlen er rettet.',
    hvorfor: 'Én dårlig besked må ikke blokere alle de andre, og den må heller ikke forsvinde. Dead-letter-køen er et sted, man kan overvåge og undersøge.',
    her: 'RabbitMQ: dead-letter-exchange "rag.dead" → kø "online-eval.dead". Service Bus: underkøen "online-eval/$DeadLetterQueue", som altid findes. Sikkerhedsnet: køen flytter selv beskeden efter 10 leveringer, hvis workeren går ned midt i den.',
    test: 'Efter 5 forsøg i dead-letter-køen med status "fejlet". Redrive: begge bedømt i første forsøg.',
  },
  {
    id: 'prefetch',
    navn: 'Prefetch og backpressure',
    hvad: 'Workeren beder om én besked ad gangen (prefetch 1). Resten venter i køen.',
    hvorfor: 'Køen tager toppen af belastningen: kommer der 100 svar på et minut, bedømmes de i workerens tempo, og chatten bliver ikke langsommere. Flere workere kan dele køen (competing consumers).',
    her: 'basic_qos(prefetch_count=1) i RabbitMQ og prefetch_count=0 i Service Bus.',
    test: 'Workeren stoppet: 2 beskeder ventede i køen og blev bedømt, da den kom igen.',
  },
  {
    id: 'eventual',
    navn: 'Eventual consistency',
    hvad: 'Scoren står først i databasen nogle sekunder efter svaret. Indtil da er data "på vej".',
    hvorfor: 'Brugeren venter ikke på dommeren (ca. 6 sek.). Prisen er, at siden skal kunne vise en mellemtilstand.',
    her: 'online_evals.status: i kø → bedømmes → færdig (eller fejlet / ikke sendt). Log viser status, til scoren kommer.',
    test: 'Svar efter 10 sek., score i databasen efter 16 sek.',
  },
];

@Component({
  selector: 'app-koe',
  imports: [RouterLink],
  template: `
    <h1>Beskedkø: online evals</h1>
    <p class="indledning">
      Hvert svar i chatten bliver bedømt af dommeren (faithfulness), men <strong>uden at brugeren venter på det</strong>. Backenden
      svarer brugeren med det samme og sender et event til en <strong>beskedkø</strong>. En <strong>worker</strong> i sin egen
      container henter eventet og lader dommeren bedømme svaret. Det er samme mønster, man bruger til alt, der er langsomt,
      dyrt eller kan fejle, og som ikke skal gøre brugerens forespørgsel langsom.
    </p>

    <nav class="indhold">
      <a href="#live">Køen lige nu</a>
      <a href="#flow">Forløbet</a>
      @for (b of begreber; track b.id) { <a [href]="'#' + b.id">{{ b.navn.split(':')[0] }}</a> }
      <a href="#rabbit-azure">RabbitMQ og Service Bus</a>
      <a href="#fejlen">Fejlen testen fandt</a>
      <a href="#graenser">Begrænsninger</a>
    </nav>

    <h2 id="live">Køen lige nu</h2>
    @if (status.value(); as s) {
      <p class="daempet lille">
        Kø: <strong>{{ s.navn }}</strong> (vælges i settings.py) · {{ s.andel * 100 }} % af chattens svar bedømmes ·
        dead-letter efter {{ s.maks_forsoeg }} forsøg · opdateres hvert 3. sekund
      </p>
      @if (s.fejl) {
        <div class="fejlboks">Kan ikke nå {{ s.navn }}: <span class="mono">{{ s.fejl }}</span>. Chatten svarer stadig, men svarene får status "ikke sendt".</div>
      }
      <div class="tal-raekke">
        <div class="tal-boks"><div class="tal">{{ s.koeer?.['online-eval'] ?? '–' }}</div><div class="etiket">venter i online-eval</div></div>
        <div class="tal-boks" [class.advarsel]="(s.koeer?.['online-eval.dead'] ?? 0) > 0">
          <div class="tal">{{ s.koeer?.['online-eval.dead'] ?? '–' }}</div><div class="etiket">i dead-letter-køen</div>
        </div>
        @for (st of s.status; track st.status) {
          <div class="tal-boks"><div class="tal">{{ st.antal }}</div><div class="etiket">{{ ONLINE_STATUS[st.status]?.tekst ?? st.status }}</div></div>
        }
        @if (faerdig(); as f) {
          <div class="tal-boks"><div class="tal">{{ score(f.faithfulness) }}</div><div class="etiket">gns. faithfulness i drift</div></div>
          <div class="tal-boks"><div class="tal">{{ dollar(f.pris_usd) }}</div><div class="etiket">dommerens pris i alt</div></div>
        }
      </div>
      @if ((s.koeer?.['online-eval.dead'] ?? 0) > 0) {
        <div class="kort raekke" style="justify-content: space-between">
          <span>Der ligger beskeder i dead-letter-køen. Når fejlen er rettet, kan de flyttes tilbage og bedømmes igen (redrive).</span>
          <button (click)="redrive()" [disabled]="arbejder()">Flyt tilbage i køen</button>
        </div>
      }
      @if (besked()) { <p class="lille">{{ besked() }}</p> }

      <div class="tabel-ramme">
        <table>
          <thead><tr><th>Svar givet</th><th>Spørgsmål</th><th>Status</th><th class="tal">Faithfulness</th><th class="tal">Forsøg</th><th class="tal">Dubletter</th><th>Fejl</th></tr></thead>
          <tbody>
            @for (o of s.seneste; track o.trace_id) {
              <tr>
                <td class="lille" style="white-space: nowrap">{{ tid(o.tid) }}</td>
                <td><a [routerLink]="['/log', o.trace_id]">{{ o.spoergsmaal }}</a></td>
                <td><span [class]="'maerke ' + (ONLINE_STATUS[o.status]?.klasse ?? '')">{{ ONLINE_STATUS[o.status]?.tekst ?? o.status }}</span></td>
                <td class="tal" [style.background]="o.faithfulness == null ? '' : scoreFarve(o.faithfulness)">{{ o.faithfulness == null ? '–' : score(o.faithfulness) }}</td>
                <td class="tal">{{ o.forsoeg }}</td>
                <td class="tal">{{ o.dubletter || '' }}</td>
                <td class="lille fejltekst">{{ o.fejl }}</td>
              </tr>
            } @empty {
              <tr><td colspan="7" class="tom">Ingen svar bedømt endnu. Stil et spørgsmål i chatten med ISO- eller help desk-tilstanden.</td></tr>
            }
          </tbody>
        </table>
      </div>
    } @else if (status.error()) {
      <div class="fejlboks">Kunne ikke hente køens status.</div>
    }

    <h2 id="flow">Forløbet</h2>
    <div class="flow">
      <div class="flow-trin"><div class="flow-navn">Chat</div><div class="flow-maal">brugeren spørger</div></div>
      <div class="pil">→</div>
      <div class="flow-trin svar"><div class="flow-navn">Backend</div><div class="flow-maal">svarer brugeren med det samme, gemmer svaret og sender eventet <span class="mono">svar.givet</span></div></div>
      <div class="pil">→</div>
      <div class="flow-trin koe"><div class="flow-navn">Beskedkø</div><div class="flow-maal">gemmer eventet på disk, til nogen henter det</div></div>
      <div class="pil">→</div>
      <div class="flow-trin worker"><div class="flow-navn">Worker</div><div class="flow-maal">henter én besked, lader dommeren bedømme, kvitterer</div></div>
      <div class="pil">→</div>
      <div class="flow-trin"><div class="flow-navn">Database</div><div class="flow-maal">online_evals: scoren vises i Log</div></div>
      <div class="flow-trin dead"><div class="flow-navn">Fejler 5 gange</div><div class="flow-maal">beskeden flyttes til dead-letter-køen, svaret får status "fejlet", og de andre beskeder fortsætter</div></div>
    </div>
    <div class="gitter to" style="margin-top: 1rem">
      <div class="kort">
        <h3>Uden kø</h3>
        <p>Backenden kalder dommeren, før den svarer. Brugeren venter ca. 6 sek. ekstra, og er dommeren nede, fejler chatten også.</p>
      </div>
      <div class="kort">
        <h3>Med kø</h3>
        <p>Chatten og dommeren er afkoblet. Er workeren eller dommeren nede, venter beskederne i køen. Er køen nede, får brugeren stadig sit svar.</p>
      </div>
    </div>

    <h2>Begreberne</h2>
    @for (b of begreber; track b.id) {
      <section class="kort begreb" [id]="b.id">
        <h3>{{ b.navn }}</h3>
        <div class="gitter">
          <div><h4>Hvad</h4><p>{{ b.hvad }}</p></div>
          <div><h4>Hvorfor</h4><p>{{ b.hvorfor }}</p></div>
          <div><h4>Her i projektet</h4><p>{{ b.her }}</p></div>
        </div>
        @if (b.test) { <p class="test">✅ Testet: {{ b.test }}</p> }
      </section>
    }

    <h2 id="rabbit-azure">RabbitMQ lokalt, Azure Service Bus i skyen</h2>
    <p class="lille daempet">
      Koden har samme grænseflade for begge (faelles/koe/): send, lyt, antal og genkoer_dead. settings.py vælger.
      Resten af koden ved ikke, hvilken kø der er bag.
    </p>
    <div class="tabel-ramme">
      <table>
        <thead><tr><th>Begreb</th><th>RabbitMQ (Docker)</th><th>Azure Service Bus (Basic)</th></tr></thead>
        <tbody>
          <tr><td>Hvor den kører</td><td>container med management-side på localhost:15672</td><td>managed tjeneste: Microsoft driver den</td></tr>
          <tr><td>Pub/sub</td><td>topic exchange + bindinger</td><td>kun køer i Basic. Topics og subscriptions kræver Standard</td></tr>
          <tr><td>Bekræftet afsendelse</td><td>publisher confirms</td><td>send_messages venter på kvittering</td></tr>
          <tr><td>Kvittering fra modtager</td><td>ack / nack (requeue)</td><td>peek-lock: complete / abandon / dead_letter</td></tr>
          <tr><td>Antal ventende</td><td>tæller ikke beskeder, der er under behandling (uden ack)</td><td>tæller også låste beskeder med, til de er kvitteret (complete)</td></tr>
          <tr><td>Tæller forsøg</td><td>x-acquired-count</td><td>delivery_count (0 ved første levering i Python-SDK'en)</td></tr>
          <tr><td>Dead-letter</td><td>dead-letter-exchange + egen kø</td><td>indbygget underkø ($DeadLetterQueue)</td></tr>
          <tr><td>Sikkerhedsnet</td><td>x-delivery-limit 10</td><td>max delivery count 10</td></tr>
          <tr><td>Lang behandling</td><td>ingen tidsgrænse på en uafsluttet besked</td><td>låsen udløber (lock duration). AutoLockRenewer fornyer den</td></tr>
          <tr><td>Dubletter</td><td>idempotent worker</td><td>idempotent worker. Basic har ikke duplicate detection</td></tr>
          <tr><td>Login</td><td>brugernavn og kode fra .env</td><td>Microsoft Entra ID (az login / managed identity), ingen nøgler</td></tr>
          <tr><td>Pris</td><td>gratis (egen drift)</td><td>0,05 USD pr. million operationer (Basic, Sweden Central). Standard: ca. 10 USD om måneden + operationer</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="fejlen">Fejlen, testen fandt</h2>
    <div class="kort">
      <p>
        Første udgave talte forsøg med headeren <span class="mono">x-delivery-count</span>. I testen med tvungen fejl blev en besked
        prøvet <strong>46 gange</strong> som "forsøg 1", nåede aldrig dead-letter-køen og blokerede beskeden bag sig.
      </p>
      <p>
        Årsagen: Fra RabbitMQ 4.0 tælles en <em>nack med requeue</em> ikke med i x-delivery-count (kun leveringer, der ikke blev
        kvitteret). Det gjorde man for at undgå, at beskeder blev dead-lettered ved et uheld. I stedet findes
        <span class="mono">x-acquired-count</span>, der tæller alle gange, beskeden er hentet. Rettelsen var én linje.
      </p>
      <p class="note">Lektien: test fejlvejen, ikke kun den glade vej. Retries og dead-letter ser rigtige ud i koden, indtil man tvinger en fejl.</p>
    </div>

    <h2 id="graenser">Begrænsninger (og hvad man ville gøre i drift)</h2>
    <div class="kort">
      <ul>
        <li>
          <strong>Dual write.</strong> Svaret gemmes i databasen, og eventet sendes til køen. De to kan ikke ske atomart: går backenden
          ned imellem, bliver svaret aldrig bedømt. Løsningen er en <strong>outbox</strong>: gem eventet i samme databasetransaktion
          som svaret, og lad en separat proces sende det og markere det som sendt.
        </li>
        <li>
          <strong>Pausen blokerer.</strong> Workeren sover selv mellem forsøgene (2-16 sek.), så imens venter de andre beskeder.
          I drift ville man bruge forsinket genlevering (scheduled messages i Service Bus, eller en ventekø med TTL i RabbitMQ).
        </li>
        <li>
          <strong>Ikke exactly-once.</strong> Køen lover kun at-least-once. Exactly-once findes i praksis kun som
          "at-least-once + idempotent modtager", og det er det, projektet gør.
        </li>
        <li>
          <strong>Rækkefølge.</strong> Med retries og flere workere kommer beskeder ikke nødvendigvis i den rækkefølge, de blev sendt.
          Det gør intet her, for hvert svar bedømmes for sig. Kræver noget rækkefølge, bruger man sessions (Service Bus Standard).
        </li>
      </ul>
    </div>
  `,
  styles: `
    :host { display: block; max-width: 1000px; }
    .indledning { line-height: 1.6; max-width: 760px; }
    nav.indhold { display: flex; flex-wrap: wrap; gap: 0.35rem; margin: 1rem 0 0.5rem; }
    nav.indhold a { font-size: 0.85rem; padding: 0.2rem 0.6rem; border: 1px solid var(--linje); border-radius: 999px; background: var(--kort); text-decoration: none; }
    nav.indhold a:hover { border-color: var(--accent); }
    section, h2[id] { scroll-margin-top: 70px; }
    .tal-boks.advarsel { border-color: #f5c2bd; background: #fdecea; }
    .fejltekst { color: var(--fejl); max-width: 260px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

    .flow { display: flex; flex-wrap: wrap; align-items: stretch; gap: 0.5rem; }
    .flow-trin { background: var(--kort); border: 1px solid var(--linje); border-radius: 8px; padding: 0.6rem 0.9rem; flex: 1 1 120px; }
    .flow-trin.svar { border-left: 4px solid #2f5bd3; }
    .flow-trin.koe { border-left: 4px solid #8a63d2; }
    .flow-trin.worker { border-left: 4px solid #1f7a4d; }
    .flow-trin.dead { border-left: 4px solid #b42318; flex-basis: 100%; }
    .flow-navn { font-weight: 700; }
    .flow-maal { font-size: 0.85rem; color: var(--daempet); margin-top: 0.2rem; }
    .pil { align-self: center; color: var(--daempet); font-size: 1.2rem; }

    .begreb { margin-top: 1rem; }
    .begreb h3 { margin-top: 0; }
    .begreb h4 { margin: 0 0 0.25rem; font-size: 0.85rem; color: var(--daempet); text-transform: uppercase; letter-spacing: 0.03em; }
    .gitter { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 1rem; }
    .gitter.to { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
    .gitter p { margin: 0; line-height: 1.5; }
    .test { margin: 0.8rem 0 0; font-size: 0.9rem; color: var(--ok); }
    .note { background: #fff8e6; border: 1px solid #f0dca0; border-radius: 6px; padding: 0.6rem 0.9rem; margin: 1rem 0 0; line-height: 1.5; }
    .kort ul { line-height: 1.6; }
    .kort li { margin-bottom: 0.4rem; }
  `,
})
export class KoeSide {
  private http = inject(HttpClient);
  protected readonly begreber = BEGREBER;
  protected readonly ONLINE_STATUS = ONLINE_STATUS;
  protected readonly score = score;
  protected readonly scoreFarve = scoreFarve;
  protected readonly dollar = dollar;
  protected readonly tid = tid;

  status = httpResource<KoeStatus>(() => '/api/koe');
  faerdig = computed(() => this.status.value()?.status.find((s) => s.status === 'faerdig'));
  arbejder = signal(false);
  besked = signal('');

  constructor() {
    // Siden viser eventual consistency live: status skifter fra "i kø" til "bedømmes" til "færdig"
    const timer = setInterval(() => this.status.reload(), 3000);
    inject(DestroyRef).onDestroy(() => clearInterval(timer));
  }

  redrive() {
    this.arbejder.set(true);
    this.http.post<{ flyttet: number }>('/api/koe/genkoer', {}).subscribe({
      next: (r) => {
        this.besked.set(`${r.flyttet} beskeder flyttet tilbage i køen.`);
        this.arbejder.set(false);
        this.status.reload();
      },
      error: () => {
        this.besked.set('Redrive fejlede. Se backendens log.');
        this.arbejder.set(false);
      },
    });
  }
}
