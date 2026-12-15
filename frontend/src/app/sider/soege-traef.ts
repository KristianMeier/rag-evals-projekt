import { Component, computed, input } from '@angular/core';
import { Traef } from '../api';

/** Tabel med træffene fra én søgning. Bruges både i et trace og på siden Søgninger.
 *  Kandidater efter plads 'antal' er hentet, men ikke givet til modellen, og vises nedtonet. */
@Component({
  selector: 'app-soege-traef',
  styles: `
    tr.ikke-givet td { opacity: 0.55; }
    tr.skille td { background: #f4f5f7; font-size: 0.8rem; color: var(--daempet); text-align: center; }
    .flyt-op { color: var(--ok); font-weight: 600; }
    .flyt-ned { color: var(--fejl); }
  `,
  template: `
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr>
            <th class="tal">Rang</th><th>Kilde</th><th>Overskrift</th><th>Afstand</th>
            @if (hybrid()) { <th class="tal" title="Plads i vektorsøgningen">Vektor</th><th class="tal" title="Plads i ordsøgningen">Ord</th><th class="tal" title="Sum af 1/(60 + plads)">RRF</th> }
            @if (reranket()) { <th class="tal" title="Plads før rerankeren">Før</th><th>Rerank-score</th> }
            <th>Uddrag</th>
          </tr>
        </thead>
        <tbody>
          @for (t of traef(); track t.rang) {
            @if (t.rang === antal() + 1) {
              <tr class="skille"><td [attr.colspan]="kolonner()">Kandidaterne herunder blev hentet, men ikke givet til modellen</td></tr>
            }
            <tr [class.ikke-givet]="t.rang > antal()">
              <td class="tal">{{ t.rang }}</td>
              <td class="mono" style="word-break: break-all; min-width: 140px">
                {{ t.kilde }}
                @if (t.dokument_version) { <div class="daempet" style="font-size: 0.75rem">version {{ t.dokument_version }}</div> }
              </td>
              <td class="lille">{{ t.overskrift }}</td>
              <td>
                <div class="afstand">
                  <div class="soejle" [style.width.px]="t.afstand * 120"></div>
                  <span class="lille mono">{{ t.afstand.toFixed(3) }}</span>
                </div>
              </td>
              @if (hybrid()) {
                <td class="tal">{{ t.vektor_rang ?? '–' }}</td>
                <td class="tal">{{ t.ord_rang ?? '–' }}</td>
                <td class="tal mono lille">{{ t.rrf_score?.toFixed(4) }}</td>
              }
              @if (reranket()) {
                <td class="tal">
                  {{ t.foer_rang }}
                  @if (t.foer_rang && t.foer_rang > t.rang) { <span class="flyt-op lille">↑{{ t.foer_rang - t.rang }}</span> }
                  @if (t.foer_rang && t.foer_rang < t.rang) { <span class="flyt-ned lille">↓{{ t.rang - t.foer_rang }}</span> }
                </td>
                <td>
                  <div class="afstand">
                    <div class="soejle" style="background: var(--accent)" [style.width.px]="(t.rerank_score ?? 0) * 120"></div>
                    <span class="lille mono">{{ t.rerank_score?.toFixed(4) }}</span>
                  </div>
                </td>
              }
              <td class="lille">
                <details>
                  <summary>{{ t.uddrag.slice(0, 80) }}…</summary>
                  <div style="white-space: pre-wrap">{{ t.uddrag }}</div>
                </details>
              </td>
            </tr>
          } @empty {
            <tr><td [attr.colspan]="kolonner()" class="tom">Ingen træf.</td></tr>
          }
        </tbody>
      </table>
    </div>
  `,
})
export class SoegeTraef {
  traef = input.required<Traef[]>();
  antal = input<number>(Number.MAX_SAFE_INTEGER); // hvor mange modellen fik

  hybrid = computed(() => this.traef().some((t) => t.ord_rang != null || t.rrf_score != null));
  reranket = computed(() => this.traef().some((t) => t.rerank_score != null));
  kolonner = computed(() => 5 + (this.hybrid() ? 3 : 0) + (this.reranket() ? 2 : 0));
}
