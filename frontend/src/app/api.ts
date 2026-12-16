// Typerne svarer til tabellerne i faelles/skema.sql og til endpoints i chatbot_backend/server.py.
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
  kilde: 'chat' | 'eval' | 'gennemgang';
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
  soegemetode: string | null;
  reranker: string | null;
  online_status?: OnlineStatus | null;
  online_faithfulness?: number | null;
}

/** Online eval af et chatsvar (tabellen online_evals). i_koe → koerer → faerdig, eller fejlet / ikke_sendt */
export type OnlineStatus = 'i_koe' | 'koerer' | 'faerdig' | 'fejlet' | 'ikke_sendt';

export interface OnlineEval {
  trace_id: string;
  status: OnlineStatus;
  faithfulness: number | null;
  begrundelse: string | null;
  dommer: string | null;
  pris_usd: number | null;
  forsoeg: number;
  dubletter: number;
  fejl: string | null;
  modtaget: string;
  faerdig: string | null;
  spoergsmaal?: string;
  tid?: string;
}

export interface KoeStatus {
  navn: string; // "RabbitMQ" eller "Azure Service Bus"
  koeer: Record<string, number> | null; // fx {"online-eval": 0, "online-eval.dead": 2}
  fejl: string | null; // hvis køen ikke kunne nås
  maks_forsoeg: number;
  andel: number;
  status: { status: OnlineStatus; antal: number; faithfulness: number | null; pris_usd: number | null; dubletter: number | null }[];
  seneste: OnlineEval[];
}

export interface Soegevalg {
  metoder: string[];
  standard_metode: string;
  rerankere: { id: string; model: string }[];
  hent: number;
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
  vektor_rang?: number | null;
  ord_rang?: number | null;
  rrf_score?: number | null;
  foer_rang?: number | null;
  rerank_score?: number | null;
  dokument_version?: string | null; // den version, der var indlæst, da der blev søgt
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
  soegemetode: string | null;
  reranker: string | null;
  hentet: number | null;
  ms_rerank: number | null;
  rerank_pris_usd: number | null;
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
  online_eval: OnlineEval | null;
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
  scores: Record<string, { gennemsnit: number; antal: number; nedre?: number; oevre?: number }> | null;
}

/** Forskellen B - A på de cases, begge kørsler har. */
export interface Sammenligning {
  scorer: string;
  forskel: number;
  nedre: number;
  oevre: number;
  p: number;
  antal: number;
  bedre: number;
  vaerre: number;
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

  gemVurdering(id: string, vurdering: VurderingTekst, note: string | null) {
    return this.http.put('/api/gennemgang/' + id, { vurdering, note });
  }

  gemGrad(id: string, sagsid: string, grad: Grad | null) {
    return this.http.put(`/api/gennemgang/${id}/pool/${sagsid}`, { grad });
  }

  gemAdfaerd(id: string, behavior: Adfaerd | null) {
    return this.http.put(`/api/gennemgang/${id}/adfaerd`, { behavior });
  }

  bekraeftResten(id: string) {
    return this.http.post<{ antal: number }>(`/api/gennemgang/${id}/bekraeft`, {});
  }

  tilfoejSag(id: string, sagsid: string) {
    return this.http.post(`/api/gennemgang/${id}/pool`, { sagsid });
  }

  gemNoeglefakta(id: string, nr: number, status: NoegleFaktum['status'], tekst: string | null) {
    return this.http.put(`/api/gennemgang/${id}/noeglefakta/${nr}`, { status, tekst });
  }

  tilfoejNoeglefakta(id: string, tekst: string) {
    return this.http.post(`/api/gennemgang/${id}/noeglefakta`, { tekst });
  }

  spoerg(spoergsmaal: string, tilstand: string, soegemetode: string, reranker: string | null) {
    return this.http.post<SvarFraChat>('/api/spoerg', { spoergsmaal, tilstand, soegemetode, reranker });
  }
}

// ---- Gennemgang af kandidater til golden dataset (trin 3) ----

/** 2 = kernesag (løser samme problem), 1 = nær variant eller delvis løsning, 0 = ikke relevant */
export type Grad = 0 | 1 | 2;
/** Når ingen sag løser spørgsmålet: sig fra (hul i videnbasen) eller spørg ind (for vagt) */
export type Adfaerd = 'refuse' | 'clarify';
export type VurderingTekst = 'bestaaet' | 'ikke_bestaaet' | null;

export interface KandidatKort {
  id: string;
  kategori: string;
  emne: string;
  spoergsmaal: string;
  vurdering: VurderingTekst;
  note: string | null;
  gennemgaaet: string | null;
  trace_id: string | null;
  trace_status: string | null;
  behavior: Adfaerd | null;
  claude_behavior: 'answer' | Adfaerd | null;
  claude_note: string | null;
  pool: number;
  maerket: number;
  claude_kerne: number;
  claude_variant: number;
  fakta: number; // nøglefakta i alt
  fakta_vurderet: number; // godkendt eller afvist af dig
  par: { c: Grad; d: Grad; n: number }[]; // Claude gav grad c, og du gav grad d, n gange
}

export interface PoolSag {
  sagsid: string;
  vektor_rang: number | null;
  ord_rang: number | null;
  model_rang: number | null;
  grad: Grad | null;
  claude_grad: Grad | null;
  claude_rang: number | null;
  claude_begrundelse: string | null;
  kategori: string | null;
  emne: string | null;
  content: string | null;
}

export interface Kandidat {
  id: string;
  kilde_sagsid: string;
  kategori: string;
  emne: string;
  frasorteret_aarsag: string;
  spoergsmaal: string;
  original_loesning: string | null;
  trace_id: string | null;
  vurdering: VurderingTekst;
  note: string | null;
  gennemgaaet: string | null;
  behavior: Adfaerd | null;
  claude_behavior: 'answer' | Adfaerd | null;
  claude_note: string | null;
  claude_importeret: string | null;
  forrige: string | null;
  naeste: string | null;
  trace: { id: string; status: string; svar: string | null; kilder: string[] | null; ms_ialt: number | null; fejl: string | null } | null;
  modellens_soegninger: { soegetekst: string; vaerktoej: string }[];
  pool: PoolSag[];
  noeglefakta: NoegleFaktum[];
}

export interface NoegleFaktum {
  id: number;
  nr: number;
  tekst: string;
  claude_tekst: string | null; // null = tilføjet af dig
  kilder: string[] | null;
  status: 'forslag' | 'godkendt' | 'afvist';
  vurderet: string | null;
}
