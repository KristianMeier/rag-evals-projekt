// Typerne svarer til tabellerne i db/init.sql og til endpoints i chatbot_backend/server.py.
// Alle kald går til /api/... på samme adresse som siden. nginx (og ng serve) sender dem videre til backenden.

import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';

export interface Tilstand {
  id: string;
  navn: string;
  vaerktoejer: string[];
}

export interface SvarFraChat {
  svar: string;
  kilder: string[];
  id: string; // trace-id
}

export interface TraceKort {
  id: string;
  tid: string;
  kilde: 'chat' | 'eval';
  tilstand: string;
  spoergsmaal: string;
  status: 'koerer' | 'ok' | 'fejl';
  ms_ialt: number | null;
  antal_modelkald: number | null;
  antal_vaerktoejskald: number | null;
  tokens_ind: number | null;
  tokens_ud: number | null;
  pris_usd: number | null;
  chat_model: string;
  prompt_hash: string;
  eval_koersel_id: number | null;
  testcase_id: string | null;
}

export interface Trin {
  id: number;
  nr: number;
  tid: string;
  type: 'modelkald' | 'vaerktoejskald';
  runde: string;
  ms: number | null;
  // modelkald
  tekst: string | null;
  taenkning: string | null;
  vaerktoejskald: { navn: string; argumenter: string }[] | null;
  finish_reason: string | null;
  tokens_ind: number | null;
  tokens_ud: number | null;
  tokens_taenkning: number | null;
  pris_usd: number | null;
  // værktøjskald
  vaerktoej: string | null;
  argumenter: Record<string, unknown> | null;
  resultat: string | null;
  tilladt: boolean | null;
  dublet: boolean | null;
}

export interface Traef {
  rang: number;
  kilde: string;
  overskrift: string;
  afstand: number;
  uddrag: string;
}

export interface Soegning {
  id: number;
  tid: string;
  trace_id: string | null;
  vaerktoej: string;
  soegetekst: string;
  antal: number;
  embed_model: string;
  ms_embed: number | null;
  ms_db: number | null;
  ms_ialt: number | null;
  fejl: string | null;
  traef: Traef[];
}

export interface TraceDetalje extends TraceKort {
  svar: string | null;
  kilder: string[] | null;
  fejl: string | null;
  temperatur: number;
  systemprompt: string;
  embed_model: string | null;
  trin: Trin[];
  soegninger: Soegning[];
}

export interface Indlaesning {
  id: number;
  tid: string;
  tabel: string;
  antal: number | null;
  frasorteret: number | null;
  embed_model: string;
  ms_ialt: number | null;
  fejl: string | null;
}

export interface Oversigt {
  chat_model: string;
  embed_model: string;
  traces: { antal: number; fejl: number; pris_usd: number; ms_gennemsnit: number | null };
  soegninger: number;
  indlaesninger: Indlaesning[];
  data: { tabel: string; antal: number }[];
}

export interface EvalKoersel {
  id: number;
  tid: string;
  faerdig: string | null;
  navn: string;
  beskrivelse: string | null;
  dataset_version: string | null;
  konfiguration: Record<string, unknown> | null;
  status: 'koerer' | 'faerdig' | 'fejl';
  antal_testcases: number;
  scores: Record<string, { gennemsnit: number; antal: number }> | null;
}

export interface EvalResultat {
  id: number;
  testcase_id: string;
  trace_id: string | null;
  scorer: string;
  score: number | null;
  begrundelse: string | null;
  spoergsmaal: string | null;
  svar: string | null;
}

export interface EvalKoerselDetalje extends EvalKoersel {
  resultater: EvalResultat[];
}

@Injectable({ providedIn: 'root' })
export class Api {
  private http = inject(HttpClient);

  spoerg(spoergsmaal: string, tilstand: string) {
    return this.http.post<SvarFraChat>('/api/spoerg', { spoergsmaal, tilstand });
  }
}
