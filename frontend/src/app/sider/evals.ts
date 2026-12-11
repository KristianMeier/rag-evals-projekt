import { httpResource } from '@angular/common/http';
import { Component, computed, inject } from '@angular/core';
import { Router } from '@angular/router';
import { EvalKoersel } from '../api';
import { score, scoreFarve, tid } from '../format';

@Component({
  selector: 'app-evals',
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
        <li><strong>recall_at_5</strong>: lå den rigtige sag blandt de 5 første søgetræf? Måles med kode.</li>
        <li><strong>mrr</strong>: 1 / rangen af den første rigtige sag (1 = øverst, 0,5 = nr. 2 …). Måles med kode.</li>
        <li><strong>faithfulness</strong>: holder svaret sig til de fundne tekster? Bedømmes af en LLM-dommer (gemma 4).</li>
        <li><strong>answer_relevance</strong>: svarer det på spørgsmålet? LLM-dommer.</li>
        <li><strong>context_relevance</strong>: var de fundne tekster relevante? LLM-dommer.</li>
      </ul>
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
                <td class="tal" [style.background]="farve(k.scores?.[s]?.gennemsnit)">{{ score(k.scores?.[s]?.gennemsnit) }}</td>
              }
            </tr>
          } @empty {
            <tr>
              <td [attr.colspan]="5 + scorere().length" class="tom">
                Ingen eval-kørsler endnu. De kommer, når vi har bygget det første golden dataset (trin 3) og eval-runneren (trin 4).
              </td>
            </tr>
          }
        </tbody>
      </table>
    </div>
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

  protected readonly tid = tid;
  protected readonly score = score;
  protected readonly farve = scoreFarve;

  aabn(k: EvalKoersel) {
    this.router.navigate(['/evals', k.id]);
  }
}
