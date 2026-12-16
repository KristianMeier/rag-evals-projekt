import { Component } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  template: `
    <header>
      <span class="logo">RAG-evals</span>
      <nav>
        <a routerLink="/chat" routerLinkActive="aktiv">Chat</a>
        <a routerLink="/log" routerLinkActive="aktiv">Log</a>
        <a routerLink="/soegninger" routerLinkActive="aktiv">Søgninger</a>
        <a routerLink="/gennemgang" routerLinkActive="aktiv">Gennemgang</a>
        <a routerLink="/evals" routerLinkActive="aktiv">Evals</a>
        <a routerLink="/koe" routerLinkActive="aktiv">Beskedkø</a>
        <a routerLink="/teori" routerLinkActive="aktiv">Teori</a>
      </nav>
    </header>
    <main>
      <router-outlet />
    </main>
  `,
})
export class App {}
