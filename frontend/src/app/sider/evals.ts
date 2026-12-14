import { httpResource } from '@angular/common/http';
import { Component, computed, inject, linkedSignal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { EvalKoersel, Sammenligning } from '../api';
import { score, scoreFarve, tid } from '../format';

@Component({
  selector: 'app-evals',
  imports: [FormsModule],
  template: `
    <div class="raekke" style="justify-content: space-between">
      <h1>Evals</h1>
      <button class="sekundaer" (click)="koersler.reload()">Opdatér</button>
    </div>

    <details class="forklaring" open>
      <summary>Hvad er en eval-kørsel?</summary>
      <p>
        En <strong>eval-kørsel</strong> sender alle testspørgsmål i et golden dataset gennem systemet og giver hvert svar en
        score fra 0 til 1 for hver måling (scorer). Hver kørsel får et navn, fx "baseline" eller "K=10", så kørsler før og efter
        en ændring kan sammenlignes. Alle svar fra en kørsel ligger også i Log med kilde "eval".
      </p>
      <ul>
        <li><strong>recall_at_5</strong>: hvor stor en andel af kernesagerne er i top 5? Har et spørgsmål flere end 5 kernesager, kan den ikke nå 1.</li>
        <li><strong>recall_loft_at_5</strong>: det samme, men delt med højst 5, så 1 altid er det bedst mulige.</li>
        <li><strong>hit_at_5</strong>: er mindst én kernesag i top 5? 1 eller 0.</li>
        <li><strong>recall_at_20</strong>: andelen af kernesagerne, der blev hentet i første trin. En reranker kan ikke redde det, der mangler her.</li>
        <li><strong>mrr</strong>: 1 / rangen af den første rigtige sag (1 = øverst, 0,5 = nr. 2 …). Måles med kode.</li>
        <li><strong>faithfulness</strong>: andelen af svarets påstande, som de fundne tekster støtter. Bedømmes af en LLM-dommer (gemma 4), som ikke er kalibreret endnu.</li>
        <li><strong>kilder_korrekte</strong>: andelen af svarets kildehenvisninger, der peger på en sag, som facit regner for relevant. Måles med kode.</li>
      </ul>
      <p>
        Tallene i parentes er et <strong>95 %-konfidensinterval</strong>. Det viser, hvor meget gennemsnittet kunne svinge,
        hvis vi tilfældigvis havde valgt andre testspørgsmål. Jo færre cases, jo bredere interval.
      </p>
    </details>

    @if (koersler.error()) { <div class="fejlboks">Kunne ikke hente eval-kørslerne.</div> }
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr>
            <th>Tid</th><th>Navn</th><th>Dataset</th><th>Status</th><th class="tal">Testcases</th>
            @for (s of scorere(); track s) { <th class="tal">{{ s }}</th> }
          </tr>
        </thead>
        <tbody>
          @for (k of koersler.value() ?? []; track k.id) {
            <tr class="klikbar" (click)="aabn(k)">
              <td class="lille" style="white-space: nowrap">{{ tid(k.tid) }}</td>
              <td>
                <strong>{{ k.navn }}</strong>
                @if (k.beskrivelse) { <div class="daempet lille">{{ k.beskrivelse }}</div> }
              </td>
              <td class="mono">{{ k.dataset_version }}</td>
              <td><span [class]="'maerke ' + (k.status === 'faerdig' ? 'ok' : k.status)">{{ k.status }}</span></td>
              <td class="tal">{{ k.antal_testcases }}</td>
              @for (s of scorere(); track s) {
                <td class="tal" [style.background]="farve(k.scores?.[s]?.gennemsnit)">
                  {{ score(k.scores?.[s]?.gennemsnit) }}
                  @if (k.scores?.[s]?.nedre != null) {
                    <div class="daempet" style="font-size: 0.75rem; white-space: nowrap">({{ score(k.scores?.[s]?.nedre) }}–{{ score(k.scores?.[s]?.oevre) }})</div>
                  }
                </td>
              }
            </tr>
          } @empty {
            <tr>
              <td [attr.colspan]="5 + scorere().length" class="tom">
                @if (koersler.isLoading()) { Henter kørsler … } @else if (!koersler.error()) {
                  Ingen eval-kørsler endnu. Kør <span class="mono">docker compose run --rm app python -m evals.koer_soegning helpdesk-v0.1</span>
                }
              </td>
            </tr>
          }
        </tbody>
      </table>
    </div>

    @if ((koersler.value()?.length ?? 0) > 1) {
      <h2>Sammenlign to kørsler</h2>
      <div class="kort">
        <div class="raekke">
          <label>Før (A) <select [ngModel]="a()" (ngModelChange)="a.set($event)">
            @for (k of koersler.value(); track k.id) { <option [ngValue]="k.id">{{ etiket(k) }}</option> }
          </select></label>
          <label>Efter (B) <select [ngModel]="b()" (ngModelChange)="b.set($event)">
            @for (k of koersler.value(); track k.id) { <option [ngValue]="k.id">{{ etiket(k) }}</option> }
          </select></label>
        </div>
        @if (forskelligtFacit()) {
          <div class="fejlboks lille" style="margin-top: 0.75rem">
            De to kørsler brugte ikke samme datasæt. Forskellen kan skyldes facit i stedet for systemet.
          </div>
        }
        <div class="tabel-ramme" style="margin-top: 0.75rem">
          <table>
            <thead><tr><th>Scorer</th><th class="tal">Forskel (B − A)</th><th class="tal">95 %-interval</th><th class="tal">p</th><th class="tal">Bedre / værre / ens</th><th>Konklusion</th></tr></thead>
            <tbody>
              @for (s of sammenligning.value() ?? []; track s.scorer) {
                <tr>
                  <td>{{ s.scorer }}</td>
                  <td class="tal"><strong>{{ fortegn(s.forskel) }}</strong></td>
                  <td class="tal">{{ fortegn(s.nedre) }} til {{ fortegn(s.oevre) }}</td>
                  <td class="tal">{{ s.p < 0.001 ? '< 0,001' : s.p.toFixed(3).replace('.', ',') }}</td>
                  <td class="tal">{{ s.bedre }} / {{ s.vaerre }} / {{ s.antal - s.bedre - s.vaerre }}</td>
                  <td>
                    @if (s.p >= 0.05) { <span class="maerke">kan være tilfældigt</span> }
                    @else if (s.forskel > 0) { <span class="maerke ok">B er bedre</span> }
                    @else { <span class="maerke fejl">B er dårligere</span> }
                  </td>
                </tr>
              } @empty { <tr><td colspan="6" class="tom">Ingen fælles cases.</td></tr> }
            </tbody>
          </table>
        </div>
        <p class="lille daempet">
          Begge kørsler måles på de samme spørgsmål, ét for ét. <strong>p</strong> er chancen for at se en mindst så stor forskel,
          hvis A og B i virkeligheden var lige gode. Under 0,05 regnes normalt for en reel forskel. Men jo flere tal man
          sammenligner, jo oftere er ét af dem under 0,05 ved et tilfælde, så vælg på forhånd, hvilken scorer der afgør det.
        </p>
      </div>
    }
  `,
})
export class EvalsSide {
  private router = inject(Router);
  koersler = httpResource<EvalKoersel[]>(() => '/api/eval/koersler');

  /** Alle scorere, der optræder i mindst én kørsel. Bliver til kolonner. */
  scorere = computed(() => {
    const navne = new Set<string>();
    for (const k of this.koersler.value() ?? []) Object.keys(k.scores ?? {}).forEach((s) => navne.add(s));
    return [...navne].sort();
  });

  // Standard: den nyeste kørsel (B) mod den nyeste rene vektorsøgning på samme datasæt (A)
  b = linkedSignal(() => this.koersler.value()?.[0]?.id ?? null);
  a = linkedSignal(() => {
    const liste = this.koersler.value() ?? [];
    const ny = liste[0];
    return (liste.find((k) => k.id !== ny.id && k.konfiguration?.['soegemetode'] === 'vektor' && !k.konfiguration?.['reranker'] && this.facit(k) === this.facit(ny)) ?? liste[1])?.id ?? null;
  });
  sammenligning = httpResource<Sammenligning[]>(() =>
    this.a() && this.b() ? `/api/eval/sammenlign?a=${this.a()}&b=${this.b()}` : undefined,
  );
  forskelligtFacit = computed(() => {
    const find = (id: number | null) => this.koersler.value()?.find((k) => k.id === id);
    const a = find(this.a()), b = find(this.b());
    return !!a && !!b && this.facit(a) !== this.facit(b);
  });

  private facit(k: EvalKoersel) {
    return `${k.dataset_version} ${k.konfiguration?.['datasaet_sha256']} ${k.konfiguration?.['split']}`;
  }
  etiket(k: EvalKoersel) {
    return `#${k.id} ${k.navn} (${k.dataset_version}, ${k.konfiguration?.['split'] ?? ''})`;
  }
  fortegn(n: number) {
    return (n > 0 ? '+' : n < 0 ? '−' : '') + Math.abs(n).toFixed(3).replace('.', ',');
  }

  protected readonly tid = tid;
  protected readonly score = score;
  protected readonly farve = scoreFarve;

  aabn(k: EvalKoersel) {
    this.router.navigate(['/evals', k.id]);
  }
}
