import { httpResource } from '@angular/common/http';
import { Component, computed, inject, input, linkedSignal, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { Adfaerd, Api, Grad, Kandidat, NoegleFaktum, PoolSag, VurderingTekst } from '../api';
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
    tr.grad2 td { background: #e7f5ee; }
    tr.grad1 td { background: #fdf8e6; }
    tr.grad0 td { color: var(--daempet); }
    .lille-knap { padding: 0.25rem 0.6rem; font-size: 0.85rem; }
    .lille-knap.til-ok { background: var(--ok); border-color: var(--ok); }
    .lille-knap.til-fejl { background: var(--fejl); border-color: var(--fejl); }
    .faktum { display: grid; grid-template-columns: 2rem 1fr auto; gap: 0.6rem; align-items: start; padding: 0.6rem 0; border-top: 1px solid var(--linje); }
    .faktum.godkendt { background: #f3faf6; }
    .faktum.afvist .faktum-tekst { text-decoration: line-through; color: var(--daempet); }
    .faktum input { width: 100%; }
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
        @if (k.claude_behavior === 'refuse' || k.claude_behavior === 'clarify') {
          <div class="claude-boks">
            <strong>Claude: ingen sag løser det. Systemet bør {{ k.claude_behavior === 'clarify' ? 'spørge ind, fordi spørgsmålet er for vagt' : 'sige fra, fordi videnbasen har et hul' }}.</strong>
            @if (k.claude_note) { <div>{{ k.claude_note }}</div> }
            <div class="lille daempet">Er du enig, skal du bare trykke "Enig" ved alle sagerne (eller "Bekræft resten").</div>
          </div>
        } @else if (k.claude_behavior === 'answer') {
          <div class="claude-boks">
            <strong>Claude fandt {{ claudeAntal(2) }} kernesager og {{ claudeAntal(1) }} nære varianter.</strong>
            @if (k.claude_note) { <div>{{ k.claude_note }}</div> }
          </div>
        } @else {
          <div class="fejlboks lille">Claudes forslag er ikke importeret endnu. Du kan selv mærke sagerne.</div>
        }
        <p class="lille daempet">
          <strong>Kernesag</strong>: løser samme problem, så en supporter kan bruge løsningen direkte. Kun kernesager tæller i scorerne. ·
          <strong>Nær variant</strong>: samme slags løsning i en anden situation, eller kun en del af løsningen ·
          <strong>Nej</strong>: hjælper ikke.
        </p>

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
                <tr [class.grad2]="p.grad === 2" [class.grad1]="p.grad === 1" [class.grad0]="p.grad === 0">
                  <td>
                    <div class="mono">{{ p.sagsid }}</div>
                    <div class="lille daempet">{{ p.kategori }} › {{ p.emne }}</div>
                  </td>
                  <td class="lille" style="white-space: nowrap">
                    @if (p.vektor_rang) { <div>vektor #{{ p.vektor_rang }}</div> }
                    @if (p.ord_rang) { <div>ord #{{ p.ord_rang }}</div> }
                    @if (p.model_rang) { <div>model #{{ p.model_rang }}</div> }
                    @if (!p.vektor_rang && !p.ord_rang && !p.model_rang) {
                      <div>{{ p.claude_grad ? 'kun Claude' : 'tilføjet af dig' }}</div>
                    }
                  </td>
                  <td class="lille" style="white-space: pre-wrap">{{ p.content ?? 'Sagen er fjernet fra søgningen, fordi den ikke har en rigtig løsning. Tryk Enig.' }}</td>
                  <td class="lille">
                    @if (p.claude_grad) {
                      <span class="maerke" [class.ok]="p.claude_grad === 2" [class.koerer]="p.claude_grad === 1">{{ navn[p.claude_grad] }} #{{ p.claude_rang }}</span>
                      <div style="margin-top: 0.3rem">{{ p.claude_begrundelse }}</div>
                    } @else if (p.claude_grad === 0) {
                      <span class="maerke">{{ navn[0] }}</span>
                    } @else {
                      <span class="daempet">ikke set</span>
                    }
                  </td>
                  <td>
                    @if (p.claude_grad !== null) {
                      <button class="lille-knap" [class.sekundaer]="p.grad !== p.claude_grad" [class.til-ok]="p.grad === p.claude_grad" (click)="saetGrad(p, p.claude_grad)">Enig</button>
                      <div class="lille daempet" style="margin: 0.4rem 0 0.2rem">eller ret til:</div>
                    }
                    <div class="raekke" style="gap: 0.3rem">
                      @for (g of grader; track g) {
                        @if (g !== p.claude_grad) {
                          <button class="lille-knap" [class.sekundaer]="p.grad !== g" [class.til-fejl]="p.grad === g && p.claude_grad !== null" (click)="saetGrad(p, g)">{{ navn[g] }}</button>
                        }
                      }
                    </div>
                  </td>
                </tr>
              }
            </tbody>
          </table>
        </div>
        @if (udenKerne()) {
          <div class="claude-boks" style="margin-top: 0.75rem">
            <strong>Ingen kernesager. Hvad skal systemet så gøre?</strong>
            <div class="raekke" style="margin-top: 0.4rem">
              <button class="lille-knap" [class.sekundaer]="k.behavior !== 'refuse'" (click)="adfaerd('refuse')">Sig fra (hul i videnbasen)</button>
              <button class="lille-knap" [class.sekundaer]="k.behavior !== 'clarify'" (click)="adfaerd('clarify')">Spørg ind (for vagt)</button>
            </div>
          </div>
        }
        <p class="lille daempet" style="margin-top: 0.75rem">
          <strong>Fundet af</strong> viser pladsen i hver søgemetode: vektor = bge-m3 på spørgsmålet · ord = ordsøgning ·
          model = systemets egen søgning · kun Claude = ingen søgemetode fandt den i top 5.
          Har både søgemetoderne og Claude overset en kernesag, kan du tilføje den her:
        </p>
        <form class="raekke" (ngSubmit)="tilfoej()">
          <input name="ny" [(ngModel)]="nySag" placeholder="Fx INC242543" />
          <button class="sekundaer" [disabled]="!nySag.trim()">Tilføj kernesag</button>
          @if (tilfoejFejl()) { <span class="lille" style="color: var(--fejl)">{{ tilfoejFejl() }}</span> }
        </form>
      </div>

      @if (k.noeglefakta.length || !udenKerne()) {
        <div class="kort">
          <h3>3. Nøglefakta: det, et rigtigt svar skal indeholde</h3>
          <p class="lille daempet">
            Facit til <strong>Answer Correctness</strong> = rigtige nøglefakta ÷ (nøglefakta + forkerte). Claude har skrevet et
            udkast ud fra kernesagerne. Godkend, ret eller afvis hvert faktum. Kun godkendte tæller, når datasættet laves.
            Du har taget stilling til <strong>{{ faktaVurderet() }} af {{ k.noeglefakta.length }}</strong>.
          </p>
          @for (f of k.noeglefakta; track f.nr) {
            <div class="faktum" [class.godkendt]="f.status === 'godkendt'" [class.afvist]="f.status === 'afvist'">
              <span class="daempet">{{ f.nr }}.</span>
              <div>
                @if (redigerer() === f.nr) {
                  <input [(ngModel)]="redigeret" (keydown.enter)="gemFaktum(f, 'godkendt', redigeret)" />
                } @else {
                  <div class="faktum-tekst">{{ f.tekst }}</div>
                }
                <div class="lille daempet">
                  @if (f.claude_tekst === null) { tilføjet af dig }
                  @else if (f.claude_tekst !== f.tekst) { rettet · Claude skrev: "{{ f.claude_tekst }}" }
                  @if (f.kilder?.length) { · fra {{ f.kilder!.join(', ') }} }
                </div>
              </div>
              <div class="raekke" style="gap: 0.3rem; flex-wrap: nowrap">
                @if (redigerer() === f.nr) {
                  <button class="lille-knap til-ok" (click)="gemFaktum(f, 'godkendt', redigeret)">Gem</button>
                  <button class="lille-knap sekundaer" (click)="redigerer.set(null)">Fortryd</button>
                } @else {
                  <button class="lille-knap" [class.sekundaer]="f.status !== 'godkendt'" [class.til-ok]="f.status === 'godkendt'" (click)="gemFaktum(f, f.status === 'godkendt' ? 'forslag' : 'godkendt')">Godkend</button>
                  <button class="lille-knap sekundaer" (click)="redigerer.set(f.nr); redigeret = f.tekst">Ret</button>
                  <button class="lille-knap" [class.sekundaer]="f.status !== 'afvist'" [class.til-fejl]="f.status === 'afvist'" (click)="gemFaktum(f, f.status === 'afvist' ? 'forslag' : 'afvist')">Afvis</button>
                }
              </div>
            </div>
          } @empty {
            <p class="lille daempet">Ingen nøglefakta endnu.</p>
          }
          <form class="raekke" style="margin-top: 0.6rem" (ngSubmit)="nytFaktum()">
            <input name="nytfaktum" [(ngModel)]="nyFaktumTekst" placeholder="Mangler et faktum? Skriv det her" style="flex: 1" />
            <button class="sekundaer" [disabled]="!nyFaktumTekst.trim()">Tilføj</button>
          </form>
        </div>
      }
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
  // (ikke, når du mærker en sag; ellers ville en note, du ikke har gemt endnu, forsvinde)
  private indlaest = computed(() => {
    const k = this.kandidat.value();
    return JSON.stringify([k?.id, k?.vurdering ?? null, k?.note ?? '']);
  });
  vurdering = linkedSignal<VurderingTekst>(() => JSON.parse(this.indlaest())[1]);
  note = linkedSignal<string>(() => JSON.parse(this.indlaest())[2]);
  gemmer = signal(false);
  gemt = linkedSignal(() => (this.indlaest(), this.vurdering(), this.note(), false));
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
  protected readonly grader: Grad[] = [2, 1, 0];
  protected readonly navn = ['Nej', 'Nær variant', 'Kernesag'];
  private pool = computed(() => this.kandidat.value()?.pool ?? []);
  claudeAntal = (g: Grad) => this.pool().filter((p) => p.claude_grad === g).length;
  taget = computed(() => this.pool().filter((p) => p.grad !== null).length);
  mangler = computed(() => this.pool().filter((p) => p.grad === null && p.claude_grad !== null).length);
  udenKerne = computed(() => this.pool().every((p) => (p.grad ?? p.claude_grad) !== 2));

  async bekraeftResten() {
    await firstValueFrom(this.api.bekraeftResten(this.id()));
    this.kandidat.update((k) => (k ? { ...k, pool: k.pool.map((x) => ({ ...x, grad: x.grad ?? x.claude_grad })) } : k));
  }

  async saetGrad(p: PoolSag, grad: Grad) {
    const ny = p.grad === grad ? null : grad; // klik igen = fortryd
    await firstValueFrom(this.api.gemGrad(this.id(), p.sagsid, ny));
    this.kandidat.update((k) => (k ? { ...k, pool: k.pool.map((x) => (x.sagsid === p.sagsid ? { ...x, grad: ny } : x)) } : k));
  }

  async adfaerd(valg: Adfaerd) {
    const ny = this.kandidat.value()?.behavior === valg ? null : valg;
    await firstValueFrom(this.api.gemAdfaerd(this.id(), ny));
    this.kandidat.update((k) => (k ? { ...k, behavior: ny } : k));
  }

  // Nøglefakta
  redigerer = signal<number | null>(null);
  redigeret = '';
  nyFaktumTekst = '';
  faktaVurderet = computed(() => (this.kandidat.value()?.noeglefakta ?? []).filter((f) => f.status !== 'forslag').length);

  async gemFaktum(f: NoegleFaktum, status: NoegleFaktum['status'], tekst: string | null = null) {
    await firstValueFrom(this.api.gemNoeglefakta(this.id(), f.nr, status, tekst));
    this.redigerer.set(null);
    this.kandidat.update((k) => (k ? { ...k, noeglefakta: k.noeglefakta.map((x) =>
      x.nr === f.nr ? { ...x, status, tekst: tekst?.trim() || x.tekst } : x) } : k));
  }

  async nytFaktum() {
    await firstValueFrom(this.api.tilfoejNoeglefakta(this.id(), this.nyFaktumTekst));
    this.nyFaktumTekst = '';
    this.kandidat.reload();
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
