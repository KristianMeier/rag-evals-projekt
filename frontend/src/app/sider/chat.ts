import { httpResource } from '@angular/common/http';
import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { Api, SvarFraChat, Tilstand } from '../api';
import { MarkdownPipe } from '../format';

interface Samtale {
  spoergsmaal: string;
  tilstand: string;
  svar?: SvarFraChat;
  fejl?: string;
  traceId?: string;
}

@Component({
  selector: 'app-chat',
  imports: [FormsModule, RouterLink, MarkdownPipe],
  template: `
    <h1>Chat</h1>
    <details class="forklaring">
      <summary>Hvad sker der, når jeg spørger?</summary>
      <p>
        Spørgsmålet sendes til backenden, som giver det til sprogmodellen sammen med de værktøjer, tilstanden tillader.
        Modellen vælger selv, om den vil søge (og hvad den søger på). Søgningen finder de mest lignende tekster i databasen,
        og modellen skriver svaret ud fra dem.
      </p>
      <p>
        Hvert spørgsmål bliver til et <strong>trace</strong> i loggen med alle trin: modelkald, søgninger, træf, tokens, tid og pris.
        Klik på linket under svaret for at se det.
      </p>
    </details>

    <form class="kort raekke" (ngSubmit)="spoerg()">
      <select name="tilstand" [(ngModel)]="tilstand">
        @for (t of tilstande.value() ?? []; track t.id) {
          <option [value]="t.id">{{ t.navn }}</option>
        }
      </select>
      <input name="spoergsmaal" [(ngModel)]="spoergsmaal" style="flex: 1; min-width: 260px"
             placeholder="Fx: Word siger at produktet ikke er aktiveret" required />
      <button [disabled]="venter() || !spoergsmaal.trim()">Spørg</button>
    </form>

    @if (venter()) {
      <div class="kort daempet">Venter på svar … {{ sekunder() }} sek.</div>
    }

    @for (s of samtaler(); track $index) {
      <div class="kort">
        <div class="raekke" style="justify-content: space-between">
          <h3>{{ s.spoergsmaal }}</h3>
          <span class="maerke">{{ navnPaa(s.tilstand) }}</span>
        </div>
        @if (s.fejl) {
          <div class="fejlboks">{{ s.fejl }}</div>
        }
        @if (s.svar; as svar) {
          <div class="svar" [innerHTML]="svar.svar | markdown"></div>
          @if (svar.kilder.length) {
            <strong class="lille">Kilder</strong>
            <ul class="lille">
              @for (k of svar.kilder; track k) { <li>{{ k }}</li> }
            </ul>
          }
        }
        @if (s.traceId) {
          <a class="lille" [routerLink]="['/log', s.traceId]">Se hvad der skete (trace {{ s.traceId }}) →</a>
        }
      </div>
    }
  `,
})
export class ChatSide {
  private api = inject(Api);

  tilstande = httpResource<Tilstand[]>(() => '/api/tilstande');
  tilstand = 'help_desk';
  spoergsmaal = '';
  samtaler = signal<Samtale[]>([]); // nyeste øverst; forsvinder, når siden genindlæses (loggen gemmer dem)
  venter = signal(false);
  sekunder = signal(0);

  navnPaa(id: string) {
    return this.tilstande.value()?.find((t) => t.id === id)?.navn ?? id;
  }

  async spoerg() {
    const samtale: Samtale = { spoergsmaal: this.spoergsmaal.trim(), tilstand: this.tilstand };
    if (!samtale.spoergsmaal) return;
    this.venter.set(true);
    this.sekunder.set(0);
    const ur = setInterval(() => this.sekunder.update((s) => s + 1), 1000);
    try {
      samtale.svar = await firstValueFrom(this.api.spoerg(samtale.spoergsmaal, samtale.tilstand));
      samtale.traceId = samtale.svar.id;
      this.spoergsmaal = '';
    } catch (e: any) {
      // Ved fejl sender backenden stadig trace-id'et med, så fejlen kan ses i loggen
      samtale.traceId = e?.error?.id;
      samtale.fejl = e?.error?.svar ?? 'Kunne ikke nå backenden.';
    } finally {
      clearInterval(ur);
      this.venter.set(false);
    }
    this.samtaler.update((liste) => [samtale, ...liste]);
  }
}
