import { httpResource } from '@angular/common/http';
import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Soegning } from '../api';
import { sek, tid } from '../format';
import { SoegeTraef } from './soege-traef';

@Component({
  selector: 'app-soegninger',
  imports: [RouterLink, SoegeTraef],
  template: `
    <div class="raekke" style="justify-content: space-between">
      <h1>Søgninger</h1>
      <button class="sekundaer" (click)="soegninger.reload()">Opdatér</button>
    </div>

    <details class="forklaring">
      <summary>Hvorfor en side kun med søgninger?</summary>
      <p>
        Søgningen (retrieval) er første halvdel af et RAG-system. Finder den ikke de rigtige tekster, kan selv den bedste
        model ikke svare rigtigt. Derfor måler man søgningen for sig selv, fx med <strong>Recall@5</strong>: lå den rigtige
        tekst blandt de 5 første træf?
      </p>
      <p>
        Bemærk, at <strong>søgeteksten</strong> er det, modellen valgte at søge på. Den er ikke altid lig med brugerens spørgsmål.
        Søgninger uden trace kommer fra andre MCP-klienter (fx OpenWebUI).
      </p>
    </details>

    @for (s of soegninger.value() ?? []; track s.id) {
      <div class="kort">
        <div class="raekke" style="justify-content: space-between">
          <h3>"{{ s.soegetekst }}"</h3>
          <span class="daempet lille">
            {{ tid(s.tid) }} · {{ s.vaerktoej }} · {{ sek(s.ms_ialt) }}
            @if (s.trace_id) { · <a [routerLink]="['/log', s.trace_id]">trace {{ s.trace_id }}</a> }
          </span>
        </div>
        @if (s.fejl) {
          <pre style="color: var(--fejl)">{{ s.fejl }}</pre>
        } @else {
          <details>
            <summary class="lille">
              {{ s.soegemetode ?? 'vektor' }}{{ s.reranker ? ' + ' + s.reranker : '' }} ·
              {{ s.traef.length }} træf · bedste: {{ s.traef[0]?.kilde }} (afstand {{ s.traef[0]?.afstand?.toFixed(3) }})
            </summary>
            <app-soege-traef [traef]="s.traef" [antal]="s.antal" />
          </details>
        }
      </div>
    } @empty {
      <div class="kort tom">Ingen søgninger endnu.</div>
    }
  `,
})
export class SoegningerSide {
  soegninger = httpResource<Soegning[]>(() => '/api/soegninger?limit=200');
  protected readonly tid = tid;
  protected readonly sek = sek;
}
