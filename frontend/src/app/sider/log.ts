import { httpResource } from '@angular/common/http';
import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { Indlaesning, Oversigt, TraceKort } from '../api';
import { dollar, ONLINE_STATUS, score, scoreFarve, sek, tal, tid } from '../format';

@Component({
  selector: 'app-log',
  imports: [FormsModule, RouterLink],
  template: `
    <div class="raekke" style="justify-content: space-between">
      <h1>Log</h1>
      <button class="sekundaer" (click)="genindlaes()">Opdatér</button>
    </div>

    <details class="forklaring">
      <summary>Hvad er et trace?</summary>
      <p>
        Et <strong>trace</strong> er ét spørgsmål hele vejen gennem systemet: hvad modellen fik, hvad den søgte på, hvilke
        tekster søgningen fandt, hvad modellen svarede, og hvor lang tid og hvor mange penge det kostede.
      </p>
      <p>
        <strong>Kilde</strong> viser, om spørgsmålet kom fra chatten eller fra en eval-kørsel (en automatisk test).
        Professionelle starter næsten altid fejlfinding her: Når et svar er dårligt, åbner man tracet og ser, om fejlen
        skete i søgningen (forkerte træf) eller i modellen (rigtige træf, forkert svar).
      </p>
    </details>

    @if (oversigt.value(); as o) {
      <div class="tal-raekke">
        <div class="tal-boks"><div class="tal">{{ tal(o.traces.antal) }}</div><div class="etiket">spørgsmål i alt</div></div>
        <div class="tal-boks"><div class="tal">{{ tal(o.traces.fejl) }}</div><div class="etiket">med fejl</div></div>
        <div class="tal-boks"><div class="tal">{{ sek(o.traces.ms_gennemsnit) }}</div><div class="etiket">gennemsnitlig svartid</div></div>
        <div class="tal-boks"><div class="tal">{{ dollar(o.traces.pris_usd) }}</div><div class="etiket">samlet pris</div></div>
        <div class="tal-boks"><div class="tal">{{ tal(o.soegninger) }}</div><div class="etiket">søgninger</div></div>
      </div>
      <p class="daempet lille">
        Chatmodel <span class="mono">{{ o.chat_model }}</span> · embedding-model <span class="mono">{{ o.embed_model }}</span> ·
        @for (d of o.data; track d.tabel) { {{ d.tabel }}: {{ tal(d.antal) }} rækker · }
      </p>
    }

    <h2>Spørgsmål</h2>
    <p class="daempet lille">
      Kolonnen <strong>Online eval</strong> er chattens svar, bedømt i baggrunden: backenden sender et event til beskedkøen,
      og en worker lader dommeren bedømme faithfulness. Derfor står der "i kø" eller "bedømmes" et øjeblik, før scoren kommer.
      Køen og teknikken bag er forklaret på siden <a routerLink="/koe">Beskedkø</a>.
    </p>
    <div class="filtre">
      <label>Kilde
        <select [ngModel]="kilde()" (ngModelChange)="kilde.set($event)">
          <option value="">Alle</option>
          <option value="chat">Chat</option>
          <option value="eval">Eval</option>
          <option value="gennemgang">Gennemgang</option>
        </select>
      </label>
      <label>Tilstand
        <select [ngModel]="tilstand()" (ngModelChange)="tilstand.set($event)">
          <option value="">Alle</option>
          <option value="normal">Normal model</option>
          <option value="iso">ISO 42001</option>
          <option value="help_desk">Help desk</option>
        </select>
      </label>
    </div>

    @if (traces.error()) { <div class="fejlboks">Kunne ikke hente loggen.</div> }
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr>
            <th>Tid</th><th>Kilde</th><th>Tilstand</th><th>Spørgsmål</th><th>Status</th>
            <th class="tal">Svartid</th><th class="tal">Modelkald</th><th class="tal">Værktøjskald</th>
            <th class="tal">Tokens ind/ud</th><th class="tal">Pris</th>
            <th title="Faithfulness, bedømt i baggrunden via beskedkøen">Online eval</th>
          </tr>
        </thead>
        <tbody>
          @for (t of traces.value() ?? []; track t.id) {
            <tr class="klikbar" (click)="aabn(t)">
              <td class="lille" style="white-space: nowrap">{{ tid(t.tid) }}</td>
              <td><span class="maerke">{{ t.kilde }}</span></td>
              <td class="lille">{{ t.tilstand }}</td>
              <td>{{ t.spoergsmaal }}@if (t.testcase_id) { <span class="daempet lille"> · {{ t.testcase_id }}</span> }</td>
              <td><span class="maerke" [class]="'maerke ' + t.status">{{ t.status }}</span></td>
              <td class="tal">{{ sek(t.ms_ialt) }}</td>
              <td class="tal">{{ t.antal_modelkald }}</td>
              <td class="tal">{{ t.antal_vaerktoejskald }}</td>
              <td class="tal">{{ tal(t.tokens_ind) }} / {{ tal(t.tokens_ud) }}</td>
              <td class="tal">{{ dollar(t.pris_usd) }}</td>
              <td style="white-space: nowrap">
                @if (t.online_status === 'faerdig') {
                  <span class="online-score" [style.background]="scoreFarve(t.online_faithfulness)">{{ t.online_faithfulness == null ? '–' : score(t.online_faithfulness) }}</span>
                } @else if (t.online_status) {
                  <span [class]="'maerke ' + ONLINE_STATUS[t.online_status].klasse">{{ ONLINE_STATUS[t.online_status].tekst }}</span>
                }
              </td>
            </tr>
          } @empty {
            <tr><td colspan="11" class="tom">Ingen spørgsmål endnu. Stil et i chatten.</td></tr>
          }
        </tbody>
      </table>
    </div>

    <h2>Indlæsninger af data</h2>
    <p class="daempet lille">
      Hver gang data indlæses igen, får søgningen nye vektorer. Derfor skal en eval altid kunne se, hvilken indlæsning den kørte mod.
    </p>
    <div class="tabel-ramme">
      <table>
        <thead><tr><th>Tid</th><th>Tabel</th><th class="tal">Rækker</th><th class="tal">Frasorteret</th><th>Embedding-model</th><th class="tal">Varighed</th><th>Fejl</th></tr></thead>
        <tbody>
          @for (i of indlaesninger.value() ?? []; track i.id) {
            <tr>
              <td class="lille">{{ tid(i.tid) }}</td>
              <td>{{ i.tabel }}</td>
              <td class="tal">{{ tal(i.antal) }}</td>
              <td class="tal">{{ tal(i.frasorteret) }}</td>
              <td class="mono">{{ i.embed_model }}</td>
              <td class="tal">{{ sek(i.ms_ialt) }}</td>
              <td class="lille" style="color: var(--fejl)">{{ i.fejl?.split('\\n')?.[0] }}</td>
            </tr>
          } @empty {
            <tr><td colspan="7" class="tom">Ingen indlæsninger logget endnu.</td></tr>
          }
        </tbody>
      </table>
    </div>
  `,
  styles: `
    .online-score { display: inline-block; min-width: 2.6rem; text-align: center; padding: 0.1rem 0.4rem; border-radius: 4px; font-variant-numeric: tabular-nums; }
  `,
})
export class LogSide {
  private router = inject(Router);
  protected readonly tid = tid;
  protected readonly sek = sek;
  protected readonly dollar = dollar;
  protected readonly tal = tal;
  protected readonly score = score;
  protected readonly scoreFarve = scoreFarve;
  protected readonly ONLINE_STATUS = ONLINE_STATUS;

  kilde = signal('');
  tilstand = signal('');
  private adresse = computed(() => {
    const p = new URLSearchParams({ limit: '300' });
    if (this.kilde()) p.set('kilde', this.kilde());
    if (this.tilstand()) p.set('tilstand', this.tilstand());
    return `/api/traces?${p}`;
  });

  oversigt = httpResource<Oversigt>(() => '/api/oversigt');
  traces = httpResource<TraceKort[]>(() => this.adresse());
  indlaesninger = httpResource<Indlaesning[]>(() => '/api/indlaesninger');

  genindlaes() {
    this.oversigt.reload();
    this.traces.reload();
    this.indlaesninger.reload();
  }

  aabn(t: TraceKort) {
    this.router.navigate(['/log', t.id]);
  }
}
