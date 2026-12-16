import { httpResource } from '@angular/common/http';
import { Component, computed, inject } from '@angular/core';
import { Router } from '@angular/router';
import { Grad, KandidatKort } from '../api';

@Component({
  selector: 'app-gennemgang',
  styles: `
    .kryds { border-collapse: collapse; width: auto; }
    .kryds th, .kryds td { padding: 0.4rem 0.9rem; text-align: center; }
    .kryds td.enig { background: #e7f5ee; font-weight: 600; }
    .kryds td.uenig { background: #fdecec; font-weight: 600; }
    .to { display: grid; grid-template-columns: auto 1fr; gap: 1.5rem; align-items: start; }
    @media (max-width: 900px) { .to { grid-template-columns: 1fr; } }
  `,
  template: `
    <div class="raekke" style="justify-content: space-between">
      <h1>Gennemgang</h1>
      <button class="sekundaer" (click)="kandidater.reload()">Opdatér</button>
    </div>

    <details class="forklaring">
      <summary>Hvad skal jeg her? (trin 3: golden dataset)</summary>
      <p>
        Hver kandidat er en rigtig help desk-sag, som blev sorteret fra ved indlæsningen, og dens beskrivelse er sendt
        til systemet som spørgsmål. <strong>Claude Cowork</strong> har læst alle sagerne i videnbasen og
        foreslået, hvilke der løser hvert spørgsmål. Du gør to ting:
      </p>
      <ul>
        <li><strong>Facit:</strong> Bekræft eller ret Claudes forslag for hver sag: kernesag, nær variant eller nej. Kernesagerne bliver facit for Recall@5 og MRR.</li>
        <li>
          <strong>Fejlanalyse:</strong> Vurdér systemets svar (bestået/ikke bestået), og skriv en kort note.
          Noterne grupperer vi bagefter i fejltyper. Det bliver taksonomien.
        </li>
      </ul>
      <p>
        <strong>Hvorfor måle enighed?</strong> Claude er her en "mærker", ligesom dommeren i trin 5. Før man stoler på
        en AI-mærker, måler man, hvor ofte den er enig med et menneske. Procent enighed er let at forstå, men kan snyde:
        når de fleste sager er "nej", er man enige det meste af tiden uden at have lavet noget.
        <strong>Cohens kappa</strong> trækker den enighed fra, man ville få ved held. 1 = perfekt, 0 = som held.
        Over 0,8 regnes normalt for meget god.
      </p>
    </details>

    @if (claudeMangler()) {
      <div class="fejlboks lille">
        Claudes forslag er ikke importeret endnu. Se <span class="mono">evals/claude/prompt.md</span>, og kør bagefter
        <span class="mono">docker compose run --rm app python -m evals.importer_claude</span>
      </div>
    }

    @if (status(); as s) {
      <div class="tal-raekke">
        <div class="tal-boks"><div class="tal">{{ s.bekraeftet }} / {{ s.medForslag }}</div><div class="etiket">af Claudes forslag bekræftet eller rettet</div></div>
        <div class="tal-boks"><div class="tal">{{ s.enighed }}</div><div class="etiket">enighed med Claude</div></div>
        <div class="tal-boks"><div class="tal">{{ s.kappa }}</div><div class="etiket">Cohens kappa</div></div>
        <div class="tal-boks"><div class="tal">{{ s.vurderet }} / {{ s.ialt }}</div><div class="etiket">svar vurderet (bestået/ikke)</div></div>
        <div class="tal-boks"><div class="tal">{{ s.huller }}</div><div class="etiket">spørgsmål uden kernesag ifølge Claude</div></div>
      </div>

      @if (s.sammenlignet) {
        <div class="kort to">
          <table class="kryds">
            <tr><th></th>@for (d of grader; track d) { <th>Du: {{ navn[d] }}</th> }</tr>
            @for (c of grader; track c) {
              <tr>
                <th>Claude: {{ navn[c] }}</th>
                @for (d of grader; track d) { <td [class.enig]="c === d" [class.uenig]="c !== d">{{ s.m[c][d] }}</td> }
              </tr>
            }
          </table>
          <div class="lille">
            <p><strong>Grøn</strong> = I er enige. <strong>Rød</strong> = du har rettet Claude.</p>
            <p>
              Over diagonalen ({{ s.forLarge }}) var Claude for large. Under diagonalen ({{ s.overset }}) gav Claude for lav en grad.
              Dem skal du især se efter, for en overset kernesag gør facit ufuldstændigt.
            </p>
          </div>
        </div>
      }
    }

    @if (huller().length) {
      <h2>Ingen sag løser det (ifølge Claude)</h2>
      <div class="tabel-ramme">
        <table>
          <thead><tr><th>Id</th><th>Kategori</th><th>Spørgsmål</th><th>Systemet bør</th><th>Claudes note</th></tr></thead>
          <tbody>
            @for (k of huller(); track k.id) {
              <tr class="klikbar" (click)="aabn(k)">
                <td class="mono">{{ k.id }}</td>
                <td class="lille">{{ k.kategori }}</td>
                <td>{{ k.spoergsmaal }}</td>
                <td class="lille" style="white-space: nowrap">{{ (k.behavior ?? k.claude_behavior) === 'clarify' ? 'spørge ind' : 'sige fra' }}</td>
                <td class="lille">{{ k.claude_note }}</td>
              </tr>
            }
          </tbody>
        </table>
      </div>
    }

    <h2>Alle kandidater</h2>
    <div class="tabel-ramme">
      <table>
        <thead>
          <tr>
            <th>Id</th><th>Kategori</th><th>Spørgsmål</th><th title="Kernesager + nære varianter">Claude</th>
            <th class="tal">Bekræftet</th><th class="tal">Rettet</th><th class="tal" title="Nøglefakta, du har godkendt eller afvist">Nøglefakta</th><th>Svaret</th>
          </tr>
        </thead>
        <tbody>
          @for (k of kandidater.value() ?? []; track k.id) {
            <tr class="klikbar" (click)="aabn(k)">
              <td class="mono">{{ k.id }}</td>
              <td class="lille">{{ k.kategori }}</td>
              <td>{{ k.spoergsmaal }}</td>
              <td class="lille" style="white-space: nowrap">
                @if (k.claude_behavior === 'answer') { {{ k.claude_kerne }}{{ k.claude_variant ? ' + ' + k.claude_variant : '' }} }
                @else if (k.claude_behavior) { <span class="maerke koerer">ingen sag</span> }
                @else { <span class="daempet">–</span> }
              </td>
              <td class="tal">{{ k.maerket }} / {{ k.pool }}</td>
              <td class="tal">
                @if (rettet(k)) {
                  <span style="color: var(--fejl); font-weight: 600">{{ rettet(k) }}</span>
                }
              </td>
              <td class="tal">
                @if (k.fakta) { <span [style.color]="k.fakta_vurderet === k.fakta ? 'var(--ok)' : ''">{{ k.fakta_vurderet }} / {{ k.fakta }}</span> }
              </td>
              <td>
                @if (k.vurdering === 'bestaaet') { <span class="maerke ok">bestået</span> }
                @else if (k.vurdering === 'ikke_bestaaet') { <span class="maerke fejl">ikke bestået</span> }
                @else if (k.trace_status === 'fejl') { <span class="maerke fejl">systemfejl</span> }
                @else { <span class="daempet lille">–</span> }
              </td>
            </tr>
          } @empty {
            <tr>
              <td colspan="8" class="tom">
                Ingen kandidater endnu. Kør <span class="mono">docker compose run --rm app python -m evals.kandidater</span>
              </td>
            </tr>
          }
        </tbody>
      </table>
    </div>
  `,
})
export class GennemgangSide {
  private router = inject(Router);
  kandidater = httpResource<KandidatKort[]>(() => '/api/gennemgang');

  claudeMangler = computed(() => {
    const liste = this.kandidater.value();
    return !!liste?.length && liste.every((k) => !k.claude_behavior);
  });

  huller = computed(() => (this.kandidater.value() ?? []).filter((k) => k.claude_behavior && k.claude_behavior !== 'answer'));
  rettet = (k: KandidatKort) => k.par.filter((x) => x.c !== x.d).reduce((s, x) => s + x.n, 0);
  protected readonly grader: Grad[] = [2, 1, 0];
  protected readonly navn = ['nej', 'nær variant', 'kernesag'];

  status = computed(() => {
    const liste = this.kandidater.value();
    if (!liste?.length) return null;
    // m[c][d]: hvor mange gange Claude gav grad c, og du gav grad d
    const m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]];
    for (const k of liste) for (const x of k.par) m[x.c][x.d] += x.n;
    const n = m.flat().reduce((s, x) => s + x, 0);
    const po = n ? (m[0][0] + m[1][1] + m[2][2]) / n : 0; // observeret enighed
    const pe = n // forventet enighed ved held
      ? this.grader.reduce<number>((s, g) => s + m[g].reduce((t, x) => t + x, 0) * (m[0][g] + m[1][g] + m[2][g]), 0) / (n * n)
      : 0;
    const kappa = n && pe < 1 ? (po - pe) / (1 - pe) : null;
    return {
      m,
      forLarge: m[2][1] + m[2][0] + m[1][0],
      overset: m[0][1] + m[0][2] + m[1][2],
      sammenlignet: n,
      medForslag: liste.filter((k) => k.claude_behavior).reduce((s, k) => s + k.pool, 0),
      bekraeftet: n,
      enighed: n ? Math.round(po * 100) + ' %' : '–',
      kappa: kappa === null ? '–' : kappa.toFixed(2).replace('.', ','),
      ialt: liste.length,
      vurderet: liste.filter((k) => k.vurdering).length,
      huller: this.huller().length,
    };
  });

  aabn(k: KandidatKort) {
    this.router.navigate(['/gennemgang', k.id]);
  }
}
