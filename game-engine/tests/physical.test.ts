/** The printed kit and the app must agree: compares puzzles.json (source of the PDFs) with the missions. */
import { describe, expect, it } from 'vitest'; import { check, normalize } from '../src'; import { load, physical as p, specs } from './load';
const ep = load(); const st = (m: string, i = 0) => ep.missions.find(x => x.id === m)!.stages[i];
describe('print and app agree', () => {
  it('every printed answer is accepted', () => {
    expect(check(st('m1').answer, p.reflection.answer)).toBe(true); expect(check(st('m2').answer, p.laws.answer)).toBe(true); expect(check(st('m3').answer, p.corridor.answer)).toBe(true); expect(check(st('m5').answer, p.bridge.answer)).toBe(true);
    expect(check(st('m6', 1).answer, p.mirror.answer)).toBe(true); expect(check(st('m7').answer, p.stairs.answer)).toBe(true); expect(check(st('m8').answer, p.sheets.authentic)).toBe(true); expect(check(st('m8', 1).answer, p.sheets.answer)).toBe(true); expect(check(st('m9', 1).answer, p.core.answer)).toBe(true);
  });
  it('the knocks heard are the knocks the stairs need', () => expect(ep.missions.find(m => m.id === 'm7')!.sound!.pattern).toEqual(p.stairs.knocks));
  it('hint 3 walks the corridor exactly as printed', () => { const h = normalize(st('m3').hints[2]).replace(/melc \w+( o data)?( \w+)? \w\b/g, ''); expect(h.match(/\b(sus|jos|dreapta|stanga)\b/g)).toEqual(p.corridor.commands.map((c: string) => p.corridor.dictionary[c])); });
  it('every mission has an internal specification', () => { for (const m of ep.missions) for (const k of ['purpose', 'steps', 'duration', 'child', 'adult', 'failure', 'ambiguity', 'recovery']) expect(specs[m.id][k]).toBeTruthy(); });
});
