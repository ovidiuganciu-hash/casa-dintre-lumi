import type { Episode } from './types';
/** Give every envelope its own place, using only places that exist in this home.
 *  Recommended places win; the rest are filled in listed order. */
export function assignPlaces(ep: Episode, have: string[]): Record<string, string> | null {
  const env = Object.keys(ep.envelopes); const ok = ep.locations.locations.map(l => l.id).filter(l => have.includes(l));
  if (ok.length < env.length) return null;
  const out: Record<string, string> = {}; const used = new Set<string>();
  for (const e of env) { const d = ep.locations.defaults[e]; if (ok.includes(d)) { out[e] = d; used.add(d); } }
  for (const e of env) if (!out[e]) { const l = ok.find(x => !used.has(x))!; out[e] = l; used.add(l); }
  return out;
}
/** Alphabetical order hides the order of play; dealt like cards, every person gets a share. */
export function shareOut(ep: Episode, people: number): string[][] {
  const env = Object.keys(ep.envelopes).sort((a, b) => ep.envelopes[a].name.localeCompare(ep.envelopes[b].name, 'ro'));
  return Array.from({ length: people }, (_, p) => env.filter((_, i) => i % people === p));
}
