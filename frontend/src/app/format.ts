// Små hjælpere til at vise tal og tider ens på alle sider.

import { Pipe, PipeTransform } from '@angular/core';
import { marked } from 'marked';

export function tid(iso: string | null | undefined): string {
  if (!iso) return '';
  return new Date(iso).toLocaleString('da-DK', { dateStyle: 'short', timeStyle: 'medium' });
}

export function sek(ms: number | null | undefined): string {
  if (ms == null) return '';
  return ms < 1000 ? `${ms} ms` : `${(ms / 1000).toFixed(1).replace('.', ',')} s`;
}

export function dollar(usd: number | null | undefined): string {
  if (usd == null) return '';
  if (usd === 0) return '$0';
  return usd < 0.01 ? `$${usd.toFixed(6)}` : `$${usd.toFixed(4)}`;
}

export function tal(n: number | null | undefined): string {
  return n == null ? '' : n.toLocaleString('da-DK');
}

export function score(s: number | null | undefined): string {
  return s == null ? '–' : s.toFixed(2).replace('.', ',');
}

/** Farve til en score fra 0 (rød) til 1 (grøn). */
export function scoreFarve(s: number | null | undefined): string {
  if (s == null) return 'transparent';
  return `hsl(${Math.round(s * 120)} 60% 85%)`;
}

/** Markdown fra modellen -> HTML. Bruges med [innerHTML], som Angular renser, så scripts o.l. aldrig køres. */
@Pipe({ name: 'markdown' })
export class MarkdownPipe implements PipeTransform {

  transform(tekst: string | null | undefined): string {
    return tekst ? (marked.parse(tekst, { async: false }) as string) : '';
  }
}

/** Gør et objekt til pæn JSON-tekst. */
@Pipe({ name: 'json2' })
export class Json2Pipe implements PipeTransform {
  transform(v: unknown): string {
    return JSON.stringify(v, null, 2);
  }
}


/** Mærke ved en score regnet mod facit (sat af evals/efterbedoem.py): "facit: udkast", hvis facit ikke er godkendt,
 *  "facit: Fable 5.2", hvis en model har godkendt det, og intet, hvis kun et menneske har. */
export function facitUdkast(konfiguration: Record<string, unknown> | null | undefined, scorer: string): string | null {
  const e = (konfiguration?.['efterbedoemt'] as Record<string, { godkendt?: boolean; godkendt_af?: string[] }> | undefined)?.[scorer];
  if (!e) return null;
  if (e.godkendt === false) return 'facit: udkast';
  const modeller = (e.godkendt_af ?? []).filter((a) => a !== 'menneske');
  return modeller.length ? 'facit: ' + modeller.map((m) => m.replace('fable-', 'Fable ')).join(', ') : null;
}

/** Online evalens status som tekst og farve (klassen på .maerke) */
export const ONLINE_STATUS: Record<string, { tekst: string; klasse: string }> = {
  i_koe: { tekst: 'i kø', klasse: 'koerer' },
  koerer: { tekst: 'bedømmes', klasse: 'koerer' },
  faerdig: { tekst: 'færdig', klasse: 'ok' },
  fejlet: { tekst: 'fejlet', klasse: 'fejl' },
  ikke_sendt: { tekst: 'ikke sendt', klasse: 'fejl' },
};
