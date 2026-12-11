import { httpResource } from '@angular/common/http';
import { Component, computed, inject } from '@angular/core';
import { Router } from '@angular/router';
import { KandidatKort } from '../api';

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
        <li><strong>Facit:</strong> Bekræft eller ret Claudes forslag for hver sag. Det bliver facit for Recall@5 og MRR.</li>
        <li>
          <strong>Fejlanalyse:</strong> Vurdér systemets svar (bestået/ikke bestået), og skriv en kort note.
          Noterne grupperer vi bagefter i fejltyper. Det bliver taksonomien.
        </li>
      </ul>
      <p>
        <strong>Hvorfor måle enighed?</strong> Claude er her en "mærker", ligesom dommeren i trin 5. Før man stoler på
        en AI-mærker, måler man, hvor ofte den er enig med et menneske. Procent enighed er let at forstå, men kan snyde:
        når næsten alle sager er "ikke relevant", er man enige det meste af tiden uden at have lavet noget.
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
        <div class="tal-boks"><div class="tal">{{ s.huller }}</div><div class="etiket">spørgsmål uden relevant sag ifølge Claude</div></div>
      </div>

      @if (s.sammenlignet) {
        <div class="kort to">
          <table class="kryds">
            <tr><th></th><th>Du: relevant</th><th>Du: ikke relevant</th></tr>
            <tr><th>Claude: relevant</th><td class="enig">{{ s.a }}</td><td class="uenig">{{ s.b }}</td></tr>
            <tr><th>Claude: ikke relevant</th><td class="uenig">{{ s.c }}</td><td class="enig">{{ s.d }}</td></tr>
          </table>
          <div class="lille">
            <p><strong>Grøn</strong> = I er enige. <strong>Rød</strong> = du har rettet Claude.</p>
            <p>
              Øverst til højre ({{ s.b }}) er sager, Claude kaldte relevante, men som ikke er det. Det er Claudes
              <em>falske positive</em>. Nederst til venstre ({{ s.c }}) er relevante sager, Claude overså. Det er de
              <em>falske negative</em>, og de er de farligste, fordi de gør facit ufuldstændigt.
            </p>
          </div>
        </div>
      }
    }

    @if (huller().length) {
      <h2>Huller i videnbasen (Claude: ingen sag løser det)</h2>
      <div class="tabel-ramme">
        <table>
          <thead><tr><th>Id</th><th>Kategori</th><th>Spørgsmål</th><th>Claudes note</th></tr></thead>
          <tbody>
            @for (k of huller(); track k.id) {
              <tr class="klikbar" (click)="aabn(k)">
                <td class="mono">{{ k.id }}</td>
                <td class="lille">{{ k.kategori }}</td>
                <td>{{ k.spoergsmaal }}</td>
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
            <th>Id</th><th>Kategori</th><th>Spørgsmål</th><th>Claude</th>
            <th class="tal">Bekræftet</th><th class="tal">Rettet</th><th>Svaret</th>
          </tr>
        </thead>
        <tbody>
          @for (k of kandidater.value() ?? []; track k.id) {
            <tr class="klikbar" (click)="aabn(k)">
              <td class="mono">{{ k.id }}</td>
              <td class="lille">{{ k.kategori }}</td>
              <td>{{ k.spoergsmaal }}</td>
              <td class="lille" style="white-space: nowrap">
                @if (k.claude_behavior === 'answer') { {{ k.claude_relevante }} sager }
                @else if (k.claude_behavior === 'refuse') { <span class="maerke koerer">ingen sag</span> }
                @else { <span class="daempet">–</span> }
              </td>
              <td class="tal">{{ k.maerket }} / {{ k.pool }}</td>
              <td class="tal">
                @if (k.claude_ja_du_nej + k.claude_nej_du_ja) {
                  <span style="color: var(--fejl); font-weight: 600">{{ k.claude_ja_du_nej + k.claude_nej_du_ja }}</span>
                }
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
              <td colspan="7" class="tom">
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

  huller = computed(() => (this.kandidater.value() ?? []).filter((k) => k.claude_behavior === 'refuse'));

  status = computed(() => {
    const liste = this.kandidater.value();
    if (!liste?.length) return null;
    const sum = (f: (k: KandidatKort) => number) => liste.reduce((s, k) => s + f(k), 0);
    // a: begge ja · b: Claude ja, du nej · c: Claude nej, du ja · d: begge nej
    const a = sum((k) => k.begge_ja), b = sum((k) => k.claude_ja_du_nej);
    const c = sum((k) => k.claude_nej_du_ja), d = sum((k) => k.begge_nej);
    const n = a + b + c + d;
    const po = n ? (a + d) / n : 0; // observeret enighed
    const pe = n ? ((a + b) * (a + c) + (c + d) * (b + d)) / (n * n) : 0; // forventet enighed ved held
    const kappa = n && pe < 1 ? (po - pe) / (1 - pe) : null;
    return {
      a, b, c, d,
      sammenlignet: n,
      medForslag: liste.filter((k) => k.claude_behavior).reduce((s, k) => s + k.pool, 0),
      bekraeftet: n,
      enighed: n ? Math.round(po * 100) + ' %' : '–',
      kappa: kappa === null ? '–' : kappa.toFixed(2).replace('.', ','),
      ialt: liste.length,
      vurderet: liste.filter((k) => k.vurdering).length,
      huller: liste.filter((k) => k.claude_behavior === 'refuse').length,
    };
  });

  aabn(k: KandidatKort) {
    this.router.navigate(['/gennemgang', k.id]);
  }
}
