import { httpResource } from '@angular/common/http';
import { Component, computed, inject, input, linkedSignal, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { Api, Kandidat, PoolSag, VurderingTekst } from '../api';
import { MarkdownPipe, sek } from '../format';

@Component({
  selector: 'app-kandidat',
  imports: [FormsModule, RouterLink, MarkdownPipe],
  styles: `
    .to-kolonner { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
    @media (max-width: 900px) { .to-kolonner { grid-template-columns: 1fr; } }
    .valg { padding: 0.6rem 1.2rem; }
    .valg.til-ok { background: var(--ok); border-color: var(--ok); }
    .valg.til-fejl { background: var(--fejl); border-color: var(--fejl); }
    textarea { width: 100%; min-height: 80px; margin-top: 0.5rem; }
    tr.relevant td { background: #e7f5ee; }
    tr.ikke-relevant td { color: var(--daempet); }
    .lille-knap { padding: 0.25rem 0.6rem; font-size: 0.85rem; }
    .lille-knap.til-ok { background: var(--ok); border-color: var(--ok); }
    .lille-knap.til-fejl { background: var(--fejl); border-color: var(--fejl); }
    .claude-boks { background: #eef2fb; border-left: 4px solid var(--accent, #3b5bdb); padding: 0.6rem 0.9rem; border-radius: 4px; }
  `,
  template: `
    @if (kandidat.value(); as k) {
      <div class="raekke" style="justify-content: space-between">
        <a routerLink="/gennemgang">← Alle kandidater</a>
        <span class="raekke">
          @if (k.forrige) { <a [routerLink]="['/gennemgang', k.forrige]">← {{ k.forrige }}</a> }
          @if (k.naeste) { <a [routerLink]="['/gennemgang', k.naeste]">{{ k.naeste }} →</a> }
        </span>
      </div>
      <h1 style="margin-top: 0.75rem">{{ k.id }} · {{ k.kategori }}</h1>

      <div class="to-kolonner">
        <div class="kort">
          <h3>Spørgsmålet</h3>
          <p style="font-size: 1.05rem">{{ k.spoergsmaal }}</p>
          <p class="lille daempet">
            Fra sag <span class="mono">{{ k.kilde_sagsid }}</span> · emne "{{ k.emne }}"<br />
            Sorteret fra, fordi: {{ k.frasorteret_aarsag }}
          </p>
          @if (k.original_loesning) {
            <details>
              <summary class="lille">Sagens egen løsning (derfor blev den sorteret fra)</summary>
              <pre>{{ k.original_loesning }}</pre>
            </details>
          }
        </div>

        <div class="kort">
          <div class="raekke" style="justify-content: space-between">
            <h3>Systemets svar</h3>
            @if (k.trace) { <a class="lille" [routerLink]="['/log', k.trace.id]">trace · {{ sek(k.trace.ms_ialt) }}</a> }
          </div>
          @if (k.modellens_soegninger.length) {
            <p class="lille daempet">
              Modellen søgte på:
              @for (s of k.modellens_soegninger; track $index) { <span class="mono">"{{ s.soegetekst }}"</span> }
            </p>
          }
          @if (k.trace?.fejl) { <div class="fejlboks lille">{{ k.trace?.fejl?.split('\\n')?.[0] }}</div> }
          <div class="svar" [innerHTML]="k.trace?.svar | markdown"></div>
          @if (k.trace?.kilder?.length) {
            <ul class="lille daempet">
              @for (kilde of k.trace?.kilder; track kilde) { <li>{{ kilde }}</li> }
            </ul>
          }
        </div>
      </div>

      <div class="kort">
        <h3>1. Din vurdering af svaret</h3>
        <p class="lille daempet">Ville en supporter kunne bruge svaret? Er der intet brugbart i databasen, er det rigtige svar at sige det.</p>
        <div class="raekke">
          <button class="valg" [class.sekundaer]="vurdering() !== 'bestaaet'" [class.til-ok]="vurdering() === 'bestaaet'"
                  (click)="vurdering.set(vurdering() === 'bestaaet' ? null : 'bestaaet')">Bestået</button>
          <button class="valg" [class.sekundaer]="vurdering() !== 'ikke_bestaaet'" [class.til-fejl]="vurdering() === 'ikke_bestaaet'"
                  (click)="vurdering.set(vurdering() === 'ikke_bestaaet' ? null : 'ikke_bestaaet')">Ikke bestået</button>
        </div>
        <textarea [ngModel]="note()" (ngModelChange)="note.set($event)"
                  placeholder="Fx: Fandt den rigtige sag, men glemte at sige, at IT skal nulstille MFA. / Opfandt et trin. / Spørgsmålet er uklart."></textarea>
        <div class="raekke" style="margin-top: 0.5rem">
          <button (click)="gem(false)" [disabled]="gemmer()">Gem</button>
          @if (k.naeste) { <button (click)="gem(true)" [disabled]="gemmer()">Gem og næste →</button> }
          @if (gemt()) { <span class="lille" style="color: var(--ok)">Gemt</span> }
        </div>
      </div>


      <div class="kort">
        <h3>2. Facit: bekræft eller ret Claudes forslag</h3>
        @if (k.claude_behavior === 'refuse') {
          <div class="claude-boks">
            <strong>Claude: ingen sag løser det.</strong>
            @if (k.claude_note) { <div>{{ k.claude_note }}</div> }
            <div class="lille daempet">Er du enig, skal du bare trykke "Enig" ved alle sagerne (eller "Bekræft resten").</div>
          </div>
        } @else if (k.claude_behavior === 'answer') {
          <div class="claude-boks">
            <strong>Claude fandt {{ claudeRelevante() }} relevante sager.</strong>
            @if (k.claude_note) { <div>{{ k.claude_note }}</div> }
          </div>
        } @else {
          <div class="fejlboks lille">Claudes forslag er ikke importeret endnu. Du kan mærke selv med Relevant/Nej.</div>
        }

        <div class="raekke" style="margin: 0.75rem 0">
          <span>Du har taget stilling til <strong>{{ taget() }} af {{ k.pool.length }}</strong> sager.</span>
          @if (mangler() > 0) {
            <button class="sekundaer" (click)="bekraeftResten()">Bekræft resten som Claude foreslår ({{ mangler() }})</button>
          }
        </div>

        <div class="tabel-ramme">
          <table>
            <thead><tr><th>Sag</th><th>Fundet af</th><th>Problem og løsning</th><th style="width: 260px">Claude</th><th style="width: 150px">Dig</th></tr></thead>
            <tbody>
              @for (p of k.pool; track p.sagsid) {
                <tr [class.relevant]="p.relevant === true" [class.ikke-relevant]="p.relevant === false">
                  <td>
                    <div class="mono">{{ p.sagsid }}</div>
                    <div class="lille daempet">{{ p.kategori }} › {{ p.emne }}</div>
                  </td>
                  <td class="lille" style="white-space: nowrap">
                    @if (p.vektor_rang) { <div>vektor #{{ p.vektor_rang }}</div> }
                    @if (p.ord_rang) { <div>ord #{{ p.ord_rang }}</div> }
                    @if (p.model_rang) { <div>model #{{ p.model_rang }}</div> }
                    @if (!p.vektor_rang && !p.ord_rang && !p.model_rang) {
                      <div>{{ p.claude_relevant ? 'kun Claude' : 'tilføjet af dig' }}</div>
                    }
                  </td>
                  <td class="lille" style="white-space: pre-wrap">{{ p.content }}</td>
                  <td class="lille">
                    @if (p.claude_relevant === true) {
                      <span class="maerke ok">relevant #{{ p.claude_rang }}</span>
                      <div style="margin-top: 0.3rem">{{ p.claude_begrundelse }}</div>
                    } @else if (p.claude_relevant === false) {
                      <span class="maerke">ikke relevant</span>
                    } @else {
                      <span class="daempet">ikke set</span>
                    }
                  </td>
                  <td>
                    @if (p.claude_relevant !== null) {
                      <div class="raekke">
                        <button class="lille-knap" [class.sekundaer]="!erEnig(p)" [class.til-ok]="erEnig(p)" (click)="enig(p, true)">Enig</button>
                        <button class="lille-knap" [class.sekundaer]="!erUenig(p)" [class.til-fejl]="erUenig(p)" (click)="enig(p, false)">Uenig</button>
                      </div>
                      @if (erUenig(p)) {
                        <div class="lille" style="color: var(--fejl); margin-top: 0.3rem">Du: {{ p.relevant ? 'relevant' : 'ikke relevant' }}</div>
                      }
                    } @else {
                      <div class="raekke">
                        <button class="lille-knap" [class.sekundaer]="p.relevant !== true" (click)="relevans(p, true)">Relevant</button>
                        <button class="lille-knap" [class.sekundaer]="p.relevant !== false" (click)="relevans(p, false)">Nej</button>
                      </div>
                    }
                  </td>
                </tr>
              }
            </tbody>
          </table>
        </div>
        <p class="lille daempet" style="margin-top: 0.75rem">
          <strong>Fundet af</strong> viser pladsen i hver søgemetode: vektor = bge-m3 på spørgsmålet · ord = ordsøgning ·
          model = systemets egen søgning · kun Claude = ingen søgemetode fandt den i top 5.
          Har både søgemetoderne og Claude overset en relevant sag, kan du tilføje den her:
        </p>
        <form class="raekke" (ngSubmit)="tilfoej()">
          <input name="ny" [(ngModel)]="nySag" placeholder="Fx INC242543" />
          <button class="sekundaer" [disabled]="!nySag.trim()">Tilføj relevant sag</button>
          @if (tilfoejFejl()) { <span class="lille" style="color: var(--fejl)">{{ tilfoejFejl() }}</span> }
        </form>
      </div>
    } @else if (kandidat.error()) {
      <div class="fejlboks">Kunne ikke hente kandidat {{ id() }}.</div>
    }
  `,
})
export class KandidatSide {
  private api = inject(Api);
  private router = inject(Router);

  id = input.required<string>(); // fra adressen /gennemgang/:id
  kandidat = httpResource<Kandidat>(() => `/api/gennemgang/${this.id()}`);

  // Det, du er ved at skrive. Nulstilles, når en anden kandidat indlæses
  vurdering = linkedSignal<VurderingTekst>(() => this.kandidat.value()?.vurdering ?? null);
  note = linkedSignal(() => this.kandidat.value()?.note ?? '');
  gemmer = signal(false);
  gemt = linkedSignal(() => (this.kandidat.value(), false));
  nySag = '';
  tilfoejFejl = signal('');

  protected readonly sek = sek;
  private naesteId = computed(() => this.kandidat.value()?.naeste);

  async gem(gaaVidere: boolean) {
    this.gemmer.set(true);
    try {
      await firstValueFrom(this.api.gemVurdering(this.id(), this.vurdering(), this.note().trim() || null));
      if (gaaVidere && this.naesteId()) {
        this.router.navigate(['/gennemgang', this.naesteId()]);
      } else {
        this.gemt.set(true);
      }
    } finally {
      this.gemmer.set(false);
    }
  }

  // Claudes forslag mod dit eget mærke
  claudeRelevante = computed(() => (this.kandidat.value()?.pool ?? []).filter((p) => p.claude_relevant).length);
  taget = computed(() => (this.kandidat.value()?.pool ?? []).filter((p) => p.relevant !== null).length);
  mangler = computed(
    () => (this.kandidat.value()?.pool ?? []).filter((p) => p.relevant === null && p.claude_relevant !== null).length,
  );
  erEnig = (p: PoolSag) => p.relevant !== null && p.relevant === p.claude_relevant;
  erUenig = (p: PoolSag) => p.relevant !== null && p.claude_relevant !== null && p.relevant !== p.claude_relevant;

  /** Enig = dit mærke bliver det samme som Claudes. Uenig = det modsatte. Klik igen = fortryd. */
  enig(p: PoolSag, enig: boolean) {
    return this.relevans(p, enig ? !!p.claude_relevant : !p.claude_relevant);
  }

  async bekraeftResten() {
    await firstValueFrom(this.api.bekraeftResten(this.id()));
    this.kandidat.update((k) =>
      k ? { ...k, pool: k.pool.map((x) => (x.relevant === null && x.claude_relevant !== null ? { ...x, relevant: x.claude_relevant } : x)) } : k,
    );
  }

  async relevans(p: PoolSag, relevant: boolean) {
    const ny = p.relevant === relevant ? null : relevant; // klik igen = fortryd
    await firstValueFrom(this.api.gemRelevans(this.id(), p.sagsid, ny));
    this.kandidat.update((k) =>
      k ? { ...k, pool: k.pool.map((x) => (x.sagsid === p.sagsid ? { ...x, relevant: ny } : x)) } : k,
    );
  }

  async tilfoej() {
    this.tilfoejFejl.set('');
    try {
      await firstValueFrom(this.api.tilfoejSag(this.id(), this.nySag));
      this.nySag = '';
      this.kandidat.reload();
    } catch (e: any) {
      this.tilfoejFejl.set(e?.error?.detail ?? 'Kunne ikke tilføje sagen.');
    }
  }
}
