import { readFileSync } from 'node:fs'; import { fileURLToPath } from 'node:url'; import type { Episode, Mission } from '../src';
const at = (p: string) => JSON.parse(readFileSync(fileURLToPath(new URL(`../../episodes/episode-01/${p}`, import.meta.url)), 'utf8'));
export const physical = at('physical/puzzles.json'); export const specs = at('physical/specs.json');
export function load(): Episode { const m = at('episode.json'); return { ...m, missions: m.missions.map((i: string): Mission => at(`missions/${i}.json`)), locations: at('locations/locations.json'), narrative: at('narrative/narrative.json') }; }
