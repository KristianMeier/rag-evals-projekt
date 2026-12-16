import { httpResource } from '@angular/common/http';
import { Component, computed, input } from '@angular/core';
import { RouterLink } from '@angular/router';
import { Soegning, TraceDetalje, Trin } from '../api';
import { dollar, Json2Pipe, MarkdownPipe, ONLINE_STATUS, score, sek, tal, tid } from '../format';
import { SoegeTraef } from './soege-traef';

@Component({
  selector: 'app-trace',
  imports: [RouterLink, MarkdownPipe, Json2Pipe, SoegeTraef],
  template: `
    <p><a routerLink="/log">← Log</a></p>

    @if (trace.error()) {
      <div class="fejlboks">Kunne ikke hente trace {{ id() }}.</div>
    }
    @if (trace.value(); as t) {
      <div class="raekke" style="justify-content: space-between">
        <h1>{{ t.spoergsmaal }}</h1>
        <span class="maerke" [class]="'maerke ' + t.status">{{ t.status }}</span>
      </div>
      <p class="daempet lille">
        Trace <span class="mono">{{ t.id }}</span> · {{ tid(t.tid) }} · kilde {{ t.kilde }}
        @if (t.testcase_id) { · testcase {{ t.testcase_id }} }
        @if (t.eval_koersel_id) { · <a [routerLink]="['/evals', t.eval_koersel_id]">eval-kørsel {{ t.eval_koersel_id }}</a> }
      </p>

      <div class="tal-raekke">
        <div class="tal-boks"><div class="tal">{{ sek(t.ms_ialt) }}</div><div class="etiket">svartid i alt</div></div>
        <div class="tal-boks"><div class="tal">{{ t.antal_modelkald }}</div><div class="etiket">modelkald</div></div>
        <div class="tal-boks"><div class="tal">{{ t.antal_vaerktoejskald }}</div><div class="etiket">værktøjskald</div></div>
        <div class="tal-boks"><div class="tal">{{ tal(t.tokens_ind) }} / {{ tal(t.tokens_ud) }}</div><div class="etiket">tokens ind / ud</div></div>
        <div class="tal-boks"><div class="tal">{{ dollar(t.pris_usd) }}</div><div class="etiket">pris</div></div>
      </div>

      <div class="kort">
        <h3>Systemets version</h3>
        <p class="lille" style="margin: 0">
          Tilstand <strong>{{ t.tilstand }}</strong> · chatmodel <span class="mono">{{ t.chat_model }}</span> ·
          temperatur {{ t.temperatur }} · prompt <span class="mono">{{ t.prompt_hash }}</span>
          @if (t.embed_model) { · embedding <span class="mono">{{ t.embed_model }}</span> }
          @if (t.soegemetode) { · søgning <strong>{{ t.soegemetode }}</strong> · reranker <strong>{{ t.reranker ?? 'ingen' }}</strong> }
        </p>
        <p class="daempet lille">
          Prompt-hashen er et fingeraftryk af systemprompten. Ændres prompten, ændres hashen, og så kan to svar ikke sammenlignes direkte.
        </p>
        <details>
          <summary class="lille">Systemprompt</summary>
          <pre>{{ t.systemprompt }}</pre>
        </details>
      </div>

      @if (t.online_eval; as o) {
        <div class="kort">
          <div class="raekke" style="justify-content: space-between">
            <h3>Online eval (bedømt i baggrunden)</h3>
            <span [class]="'maerke ' + ONLINE_STATUS[o.status].klasse">{{ ONLINE_STATUS[o.status].tekst }}</span>
          </div>
          <p class="lille" style="margin: 0">
            Faithfulness <strong>{{ o.faithfulness == null ? '–' : score(o.faithfulness) }}</strong>
            · forsøg {{ o.forsoeg }}
            @if (o.dubletter) { · {{ o.dubletter }} dubletter sprunget over }
            @if (o.dommer) { · dommer <span class="mono">{{ o.dommer }}</span> }
            @if (o.pris_usd != null) { · {{ dollar(o.pris_usd) }} }
            · modtaget {{ tid(o.modtaget) }} @if (o.faerdig) { · færdig {{ tid(o.faerdig) }} }
          </p>
          @if (o.fejl) { <pre style="color: var(--fejl)">{{ o.fejl }}</pre> }
          @if (o.begrundelse) {
            <details><summary class="lille">Dommerens påstande</summary><pre>{{ o.begrundelse }}</pre></details>
          }
          <p class="daempet lille">Se køen og teknikken på siden <a routerLink="/koe">Beskedkø</a>.</p>
        </div>
      }

      @if (t.fejl) {
        <div class="kort">
          <h3>Fejl</h3>
          <pre style="color: var(--fejl)">{{ t.fejl }}</pre>
        </div>
      }

      <h2>Forløb</h2>
      <details class="forklaring">
        <summary>Sådan læser du forløbet</summary>
        <ul>
          <li><strong>Modelkald</strong>: sprogmodellen får hele samtalen indtil nu. Den svarer enten med tekst (så er den færdig) eller beder om et værktøj.</li>
          <li><strong>Værktøjskald</strong>: backenden kalder MCP-serveren, som søger i databasen. Under kaldet ses søgningens træf i den rækkefølge, modellen fik dem.</li>
          <li><strong>Afstand</strong> er cosinus-afstanden mellem søgeteksten og teksten i databasen: 0 = ens, 1 = intet til fælles. Kort søjle = god match.</li>
          <li><strong>Tænkning</strong>: qwen 4 tænker, før den svarer. Tænke-tokens betales som almindelige tokens ud.</li>
        </ul>
      </details>

      <div class="tidslinje">
        @for (trin of t.trin; track trin.id) {
          <div class="kort trin" [class.vaerktoej]="trin.type === 'vaerktoejskald'">
            @if (trin.type === 'modelkald') {
              <div class="raekke" style="justify-content: space-between">
                <h3>{{ trin.nr }}. Modelkald · runde {{ trin.runde }}</h3>
                <span class="daempet lille">
                  {{ sek(trin.ms) }} · {{ tal(trin.tokens_ind) }} ind / {{ tal(trin.tokens_ud) }} ud
                  @if (trin.tokens_taenkning) { (heraf {{ tal(trin.tokens_taenkning) }} tænkning) }
                  · {{ dollar(trin.pris_usd) }} · {{ trin.finish_reason }}
                </span>
              </div>
              @if (trin.taenkning) {
                <details>
                  <summary class="lille">Modellens tænkning</summary>
                  <pre>{{ trin.taenkning }}</pre>
                </details>
              }
              @if (trin.vaerktoejskald?.length) {
                <p class="lille" style="margin-bottom: 0">Modellen beder om:</p>
                @for (k of trin.vaerktoejskald; track $index) {
                  <div class="mono">{{ k.navn }}({{ k.argumenter }})</div>
                }
              }
              @if (trin.tekst) {
                <div class="svar" [innerHTML]="trin.tekst | markdown"></div>
              }
            } @else {
              <div class="raekke" style="justify-content: space-between">
                <h3>{{ trin.nr }}. Værktøjskald · {{ trin.vaerktoej }}</h3>
                <span class="daempet lille">
                  {{ sek(trin.ms) }}
                  @if (trin.dublet) { <span class="maerke koerer">dublet – ikke kørt igen</span> }
                  @if (trin.tilladt === false) { <span class="maerke fejl">ikke tilladt</span> }
                </span>
              </div>
              <div class="mono">{{ trin.argumenter | json2 }}</div>
              @if (soegningTil(trin); as s) {
                <p class="lille">
                  Søgte på <strong>"{{ s.soegetekst }}"</strong> · {{ s.soegemetode ?? 'vektor' }}
                  @if (s.reranker) { + {{ s.reranker }} }
                  · embedding {{ sek(s.ms_embed) }} · database {{ sek(s.ms_db) }}
                  @if (s.ms_rerank !== null) { · reranker {{ sek(s.ms_rerank) }} }
                </p>
                <app-soege-traef [traef]="s.traef" [antal]="s.antal" />
              }
              <details>
                <summary class="lille">Det, modellen fik tilbage (præcis tekst)</summary>
                <pre>{{ trin.resultat }}</pre>
              </details>
            }
          </div>
        } @empty {
          <div class="kort daempet">Ingen trin logget.</div>
        }
      </div>

      <h2>Svar</h2>
      <div class="kort">
        <div class="svar" [innerHTML]="t.svar | markdown"></div>
        @if (t.kilder?.length) {
          <strong class="lille">Kilder</strong>
          <ul class="lille">
            @for (k of t.kilder; track k) { <li>{{ k }}</li> }
          </ul>
        }
      </div>
    }
  `,
})
export class TraceSide {
  id = input.required<string>(); // fra adressen /log/:id
  trace = httpResource<TraceDetalje>(() => `/api/traces/${this.id()}`);

  protected readonly tid = tid;
  protected readonly sek = sek;
  protected readonly dollar = dollar;
  protected readonly tal = tal;
  protected readonly score = score;
  protected readonly ONLINE_STATUS = ONLINE_STATUS;

  /** Værktøjskald, der faktisk blev kørt (tilladt og ikke dublet), parret i rækkefølge med søgningerne. */
  private parring = computed(() => {
    const t = this.trace.value();
    const kort = new Map<number, Soegning>();
    if (!t) return kort;
    const koerte = t.trin.filter((x) => x.type === 'vaerktoejskald' && x.tilladt && !x.dublet);
    koerte.forEach((trin, i) => {
      if (t.soegninger[i]) kort.set(trin.id, t.soegninger[i]);
    });
    return kort;
  });

  soegningTil(trin: Trin) {
    return this.parring().get(trin.id);
  }
}
