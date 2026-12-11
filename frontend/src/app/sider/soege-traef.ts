import { Component, input } from '@angular/core';
import { Traef } from '../api';

/** Tabel med træffene fra én søgning. Bruges både i et trace og på siden Søgninger. */
@Component({
  selector: 'app-soege-traef',
  template: `
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr><th class="tal">Rang</th><th>Kilde</th><th>Overskrift</th><th>Afstand</th><th>Uddrag</th></tr>
        </thead>
        <tbody>
          @for (t of traef(); track t.rang) {
            <tr>
              <td class="tal">{{ t.rang }}</td>
              <td class="mono" style="word-break: break-all; min-width: 140px">{{ t.kilde }}</td>
              <td class="lille">{{ t.overskrift }}</td>
              <td>
                <div class="afstand">
                  <div class="soejle" [style.width.px]="t.afstand * 120"></div>
                  <span class="lille mono">{{ t.afstand.toFixed(3) }}</span>
                </div>
              </td>
              <td class="lille">
                <details>
                  <summary>{{ t.uddrag.slice(0, 80) }}…</summary>
                  <div style="white-space: pre-wrap">{{ t.uddrag }}</div>
                </details>
              </td>
            </tr>
          } @empty {
            <tr><td colspan="5" class="tom">Ingen træf.</td></tr>
          }
        </tbody>
      </table>
    </div>
  `,
})
export class SoegeTraef {
  traef = input.required<Traef[]>();
}
