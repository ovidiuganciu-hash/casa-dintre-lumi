import { describe, expect, it } from 'vitest';
import * as E from '../src'; import { load } from './load';
const ep = load(); const now = 1_000_000;
const start = (mode = 'standard') => E.createSession(ep, { now, timerMode: mode, team: ' Popescu ', players: ['Ana', '', 'Ion '] });
const right = (a: E.AnswerSpec): E.Submission => a.type === 'text' ? a.accept[0] : a.type === 'texts' ? a.fields.map(f => f.accept[0]) : a.value;
const find = (s: E.Session, id: string) => E.confirmSeal(ep, s, id, ep.envelopes[E.mission(ep, id).envelope].seal).s;
function solve(s: E.Session, id: string) { s = find(s, id); for (const st of E.mission(ep, id).stages) { const r = E.submit(ep, s, id, right(st.answer), now); expect(r.correct).toBe(true); s = r.s; } return s; }
const upTo = (ids: string[], s = start()) => ids.reduce(solve, s);

describe('session and timer', () => {
  it('starts with the letter, one open mission and the intro queued', () => {
    const s = start(); expect(s.team).toBe('Popescu'); expect(s.players).toEqual(['Ana', 'Ion']); expect(s.artifacts).toEqual(['scrisoare']);
    expect(E.available(ep, s).map(m => m.id)).toEqual(['m1']); expect(s.queue[0].line).toBe('intro');
  });
  it('counts, pauses and resumes exactly', () => {
    let s = start(); expect(E.elapsed(s, now + 5000)).toBe(5000); s = E.pause(s, now + 5000); expect(E.elapsed(s, now + 999999)).toBe(5000);
    s = E.resume(s, now + 20000); expect(E.elapsed(s, now + 21000)).toBe(6000);
  });
  it('never goes negative, and relaxed mode has no countdown', () => {
    expect(E.remaining(ep, start('provocare'), now + 61 * 60000)).toBe(0); expect(E.remaining(ep, start('relaxat'), now)).toBeNull();
    expect(E.remaining(ep, start('extins'), now)).toBe(120 * 60000);
  });
  it('survives a refresh, and does not charge a night away', () => { const s = start(); expect(E.wakeUp(s, now + 5000, now + 60000)).toBe(s); const w = E.wakeUp(s, now + 5000, now + 9e7); expect(w.since).toBeNull(); expect(w.elapsed).toBe(5000); expect(E.wakeUp(s, NaN, now + 9e7)).toBe(s); });
  it('stays playable after time expires', () => { const s = find(start('provocare'), 'm1'); expect(E.submit(ep, s, 'm1', 'spirala', now + 1e8).correct).toBe(true); });
});
describe('answers', () => {
  const text = (a: string): E.AnswerSpec => ({ type: 'text', accept: [a] });
  it('ignores case, diacritics (comma and cedilla), spaces and punctuation', () => {
    for (const v of ['ACASĂ', 'acasa', ' Acasă! ', 'a casă']) expect(E.check(text('acasă'), v)).toBe(true);
    expect(E.check(text('dați-mi'), 'daţi mi')).toBe(true); expect(E.check(text('acasă'), 'casa')).toBe(false); expect(E.check(text('acasă'), '')).toBe(false);
  });
  it('keeps leading zeros', () => { const c: E.AnswerSpec = { type: 'code', value: '007' }; expect(E.check(c, '007')).toBe(true); expect(E.check(c, '7')).toBe(false); });
  it('checks order, slots, fields and directions', () => {
    const o = [{ id: 'a', label: 'A' }, { id: 'b', label: 'B' }];
    expect(E.check({ type: 'sequence', value: ['a', 'b'], options: o }, ['b', 'a'])).toBe(false); expect(E.check({ type: 'choices', slots: ['1', '2'], value: ['a', 'b'], options: o }, ['a', 'b'])).toBe(true);
    expect(E.check({ type: 'directions', value: ['sus', 'jos'] }, ['sus', 'jos'])).toBe(true); expect(E.check({ type: 'texts', fields: [{ label: 'x', accept: ['ceas'] }] }, ['CEAS'])).toBe(true);
    expect(E.isComplete({ type: 'choices', slots: ['1', '2'], value: ['a', 'b'], options: o }, ['a', ''])).toBe(false);
  });
  it('gives contextual feedback without the answer', () => {
    const r = E.submit(ep, find(start(), 'm1'), 'm1', 'pana', now); expect(r.correct).toBe(false); expect(r.feedback).toContain('întuneric'); expect(r.s.attempts['m1/fereastra']).toBe(1);
  });
  it('recognises the two mirror words in the wrong order', () => { const s = solve(solve(upTo(['m1', 'm2', 'm3']), 'm4'), 'm5'); let x = find(s, 'm6'); x = E.submit(ep, x, 'm6', ['oglinda', 'perna', 'ceas'], now).s; expect(E.submit(ep, x, 'm6', 'ochi doi', now).feedback).toContain('Brațul lung'); });
});
describe('envelopes', () => {
  it('accepts only the active seal and protects the others', () => {
    const s = start(); expect(E.confirmSeal(ep, s, 'm1', '418').result).toBe('ok'); expect(E.confirmSeal(ep, s, 'm1', '275')).toMatchObject({ result: 'asleep', envelope: 'Vulpea' });
    expect(E.confirmSeal(ep, s, 'm1', '000').result).toBe('unknown'); expect(E.confirmSeal(ep, s, 'm5', '864').result).toBe('unknown');
  });
  it('refuses an answer before the envelope is found', () => expect(E.submit(ep, start(), 'm1', 'spirala', now).correct).toBe(false));
  it('assigns distinct places for any nine available locations', () => {
    const all = ep.locations.locations.map(l => l.id); let n = 0;
    for (let mask = 0; mask < 1 << all.length; mask++) { const have = all.filter((_, i) => mask >> i & 1); if (have.length !== 9) continue; n++; const p = E.assignPlaces(ep, have)!; expect(new Set(Object.values(p)).size).toBe(9); expect(Object.values(p).every(x => have.includes(x))).toBe(true); }
    expect(n).toBe(2002); expect(E.assignPlaces(ep, all.slice(0, 8))).toBeNull(); expect(E.assignPlaces(ep, all)).toEqual(ep.locations.defaults);
  });
  it('splits the envelopes without revealing the order of play', () => { const h = E.shareOut(ep, 3); expect(h.map(x => x.length)).toEqual([3, 3, 3]); expect(new Set(h.flat()).size).toBe(9); expect(h.flat()).not.toEqual(ep.missions.map(m => m.envelope)); });
});
describe('graph', () => {
  /** every order in which the open missions can be taken */
  function orders(solved: string[] = []): string[][] { const open = ep.missions.filter(m => !solved.includes(m.id) && m.requires.every(r => solved.includes(r))); return open.length ? open.flatMap(m => orders([...solved, m.id])) : [solved]; }
  it('opens both parallel pairs and waits for both', () => {
    let s = upTo(['m1', 'm2', 'm3']); expect(E.available(ep, s).map(m => m.id)).toEqual(['m4', 'm5']); s = solve(s, 'm5'); expect(E.available(ep, s).map(m => m.id)).toEqual(['m4']);
    s = solve(s, 'm4'); expect(E.available(ep, s).map(m => m.id)).toEqual(['m6', 'm7']);
  });
  it('can be completed in every order, to every ending, with every reply', () => {
    const all = orders(); expect(all).toHaveLength(4);
    for (const o of all) for (const end of ep.endings) for (const c of ep.narrative.choice.options) {
      let s = upTo(o); expect(E.choicePending(ep, s)).toBe(true); s = E.choose(ep, s, c.id); expect(E.missionsDone(ep, s)).toBe(true);
      expect(new Set(s.artifacts)).toEqual(new Set(Object.keys(ep.artifacts))); s = E.finish(ep, s, end.id, now + 60000); expect(s.ending).toBe(end.id); expect(s.since).toBeNull();
      expect(ep.narrative.endings[end.id].echo[c.id]).toBeTruthy();
    }
  });
  it('keeps the state of one branch while the other is played', () => { let s = find(upTo(['m1', 'm2', 'm3']), 'm4'); s = E.submit(ep, s, 'm4', ['tablou', 'covor', 'ceainic'], now).s; s = solve(s, 'm5'); expect(s.stage.m4).toBe(1); expect(s.found).toContain('m4'); });
  it('does not end early or twice', () => { expect(E.finish(ep, start(), 'acasa', now).ending).toBeNull(); const s = E.finish(ep, upTo(orders()[0]), 'acasa', now); expect(E.finish(ep, s, 'drum', now).ending).toBe('acasa'); });
  it('names the Echo only after the fourth side is read', () => {
    let s = upTo(orders()[0]); expect(E.nameEcho(ep, s, 'Tudor').echoName).toBeNull(); expect(E.submitOptional(ep, s, 'casa').correct).toBe(false); s = E.submitOptional(ep, s, 'DAȚI-MI UN NUME').s; s = E.nameEcho(ep, s, ' Tudor ');
    expect(E.fillLine(ep.narrative.lines['final-drum'].text, s)).toContain('Tudor vorbește'); expect(E.fillLine('{ecou}', start())).toBe('Ecoul');
  });
});
describe('hints and saving', () => {
  it('reveals hints one by one and stops at three', () => { let s = find(start(), 'm1'); for (let i = 1; i <= 5; i++) { s = E.takeHint(ep, s, 'm1'); expect(s.hints['m1/fereastra']).toBe(Math.min(3, i)); } expect(E.totalHints(s)).toBe(3); });
  it('restores a saved game exactly', () => { const s = upTo(['m1', 'm2']); expect(E.restore(ep, JSON.stringify(s))).toEqual(s); });
  it('rejects damaged, foreign or old saves', () => { const s = start(); for (const bad of [null, '', '{', '{}', 'null', JSON.stringify({ ...s, v: 2 }), JSON.stringify({ ...s, solved: ['x'] }), JSON.stringify({ ...s, elapsed: 'a' }), JSON.stringify({ ...s, queue: [{ line: 'x' }] })]) expect(E.restore(ep, bad)).toBeNull(); });
});
describe('configuration', () => {
  it('episode 1 is valid', () => expect(E.validateEpisode(ep)).toEqual([]));
  const broken = (f: (e: E.Episode) => void) => { const c = structuredClone(ep); f(c); return E.validateEpisode(c).join('\n'); };
  it('detects cycles, missing references, leaks and bad options', () => {
    expect(broken(e => { e.missions[0].requires = ['m9']; })).toContain('unreachable'); expect(broken(e => { e.missions[3].requires = ['zz']; })).toContain('unknown requirement');
    expect(broken(e => { e.missions[2].stages[0].hints[0] = 'Scrieți PRAG'; })).toContain('hint 1 contains'); expect(broken(e => { (e.missions[0].stages[0].answer as { value: string }).value = 'x'; })).toContain('not an option');
    expect(broken(e => { delete e.narrative.lines['m2-out']; })).toContain('missing line'); expect(broken(e => { e.endings.pop(); })).toContain('two endings'); expect(broken(e => { e.missions[4].envelope = 'cerbul'; })).toContain('duplicate envelope');
  });
});
