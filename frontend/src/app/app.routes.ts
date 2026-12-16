import { Routes } from '@angular/router';
import { ChatSide } from './sider/chat';
import { EvalDetaljeSide } from './sider/eval-detalje';
import { EvalsSide } from './sider/evals';
import { GennemgangSide } from './sider/gennemgang';
import { KandidatSide } from './sider/kandidat';
import { KoeSide } from './sider/koe';
import { LogSide } from './sider/log';
import { SoegningerSide } from './sider/soegninger';
import { TeoriSide } from './sider/teori';
import { TraceSide } from './sider/trace';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'chat' },
  { path: 'chat', component: ChatSide, title: 'Chat' },
  { path: 'log', component: LogSide, title: 'Log' },
  { path: 'log/:id', component: TraceSide, title: 'Trace' },
  { path: 'soegninger', component: SoegningerSide, title: 'Søgninger' },
  { path: 'evals', component: EvalsSide, title: 'Evals' },
  { path: 'evals/:id', component: EvalDetaljeSide, title: 'Eval-kørsel' },
  { path: 'gennemgang', component: GennemgangSide, title: 'Gennemgang' },
  { path: 'gennemgang/:id', component: KandidatSide, title: 'Kandidat' },
  { path: 'teori', component: TeoriSide, title: 'Teori' },
  { path: 'koe', component: KoeSide, title: 'Beskedkø' },
  { path: '**', redirectTo: 'chat' },
];
