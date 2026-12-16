import { httpResource } from '@angular/common/http';
import { Component, computed, input, signal } from '@angular/core';
import { RouterLink } from '@angular/router';
import { EvalKoerselDetalje, EvalResultat } from '../api';
import { facitUdkast, Json2Pipe, score, scoreFarve, tid } from '../format';

interface Raekke {
  testcase_id: string;
  spoergsmaal: string | null;
  trace_id: string | null;
  scores: Record<string, EvalResultat>;
}

@Component({
  selector: 'app-eval-detalje',
  imports: [RouterLink, Json2Pipe],
  template: `
    <p><a routerLink="/evals">← Evals</a></p>

    @if (koersel.error()) { <div class="fejlboks">Kunne ikke hente eval-kørsel {{ id() }}.</div> }
    @if (koersel.value(); as k) {
      <h1>{{ k.navn }}</h1>
      <p class="daempet lille">
        Kørsel {{ k.id }} · {{ tid(k.tid) }} · dataset <span class="mono">{{ k.dataset_version }}</span> · {{ k.status }}
      </p>
      @if (k.beskrivelse) { <p>{{ k.beskrivelse }}</p> }
      @if (k.konfiguration) {
        <details class="kort">
          <summary>Konfiguration (hvad var systemet sat til?)</summary>
          <pre>{{ k.konfiguration | json2 }}</pre>
        </details>
      }

      <div class="tal-raekke">
        @for (s of scorere(); track s) {
          <div class="tal-boks" [style.background]="farve(gennemsnit()[s])">
            <div class="tal">{{ score(gennemsnit()[s]) }}</div>
            <div class="etiket">{{ s }}@if (udkast(s)) { <br /><span class="maerke koerer">{{ udkast(s) }}</span> }</div>
          </div>
        }
      </div>

      <p class="daempet lille">Klik på en score for at se begrundelsen. Rød = 0, grøn = 1.</p>
      <div class="tabel-ramme">
        <table>
          <thead>
            <tr>
              <th>Testcase</th><th>Spørgsmål</th>
              @for (s of scorere(); track s) { <th class="tal">{{ s }}</th> }
            </tr>
          </thead>
          <tbody>
            @for (r of raekker(); track r.testcase_id) {
              <tr>
                <td class="mono" style="white-space: nowrap">
                  @if (r.trace_id) { <a [routerLink]="['/log', r.trace_id]">{{ r.testcase_id }}</a> } @else { {{ r.testcase_id }} }
                </td>
                <td class="lille">{{ r.spoergsmaal }}</td>
                @for (s of scorere(); track s) {
                  <td class="tal klikbar" style="cursor: pointer" [style.background]="farve(r.scores[s]?.score)"
                      (click)="valgt.set(r.scores[s] ?? null)">
                    {{ score(r.scores[s]?.score) }}
                  </td>
                }
              </tr>
            } @empty {
              <tr><td [attr.colspan]="2 + scorere().length" class="tom">Ingen resultater i denne kørsel endnu.</td></tr>
            }
          </tbody>
        </table>
      </div>

      @if (valgt(); as v) {
        <div class="kort" style="margin-top: 1rem">
          <h3>{{ v.testcase_id }} · {{ v.scorer }} = {{ score(v.score) }}</h3>
          <p style="white-space: pre-wrap">{{ v.begrundelse || 'Ingen begrundelse.' }}</p>
          @if (v.trace_id) { <a [routerLink]="['/log', v.trace_id]">Se tracet →</a> }
        </div>
      }
    }
  `,
})
export class EvalDetaljeSide {
  id = input.required<string>(); // fra adressen /evals/:id
  koersel = httpResource<EvalKoerselDetalje>(() => `/api/eval/koersler/${this.id()}`);
  valgt = signal<EvalResultat | null>(null);

  scorere = computed(() => [...new Set((this.koersel.value()?.resultater ?? []).map((r) => r.scorer))].sort());

  /** Én række pr. testcase med en celle pr. scorer. */
  raekker = computed<Raekke[]>(() => {
    const kort = new Map<string, Raekke>();
    for (const r of this.koersel.value()?.resultater ?? []) {
      const raekke = kort.get(r.testcase_id) ?? { testcase_id: r.testcase_id, spoergsmaal: r.spoergsmaal, trace_id: r.trace_id, scores: {} };
      raekke.scores[r.scorer] = r;
      raekke.trace_id ??= r.trace_id;
      kort.set(r.testcase_id, raekke);
    }
    return [...kort.values()];
  });

  gennemsnit = computed(() => {
    const ud: Record<string, number> = {};
    for (const s of this.scorere()) {
      const v = (this.koersel.value()?.resultater ?? []).filter((r) => r.scorer === s && r.score != null).map((r) => r.score!);
      if (v.length) ud[s] = v.reduce((a, b) => a + b, 0) / v.length;
    }
    return ud;
  });

  protected readonly tid = tid;
  protected readonly score = score;
  protected readonly farve = scoreFarve;
  udkast = (s: string) => facitUdkast(this.koersel.value()?.konfiguration, s);
}
