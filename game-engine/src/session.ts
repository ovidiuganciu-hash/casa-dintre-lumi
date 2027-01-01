import { check, feedbackFor } from './answers';
import type { Episode, Mission, Session, Stage, Submission } from './types';

export function createSession(ep: Episode, o: { now: number; timerMode: string; team?: string; players?: string[]; places?: Record<string, string> }): Session {
  return {
    v: 3, episode: ep.id, startedAt: o.now, timerMode: o.timerMode, elapsed: 0, since: o.now,
    team: (o.team ?? '').trim(), players: (o.players ?? []).map(p => p.trim()).filter(Boolean), places: o.places ?? { ...ep.locations.defaults },
    found: [], stage: {}, solved: [], hints: {}, placeHints: {}, attempts: {}, solvedAt: {}, artifacts: [...ep.startArtifacts],
    flags: {}, echoName: null, optionalDone: false, ending: null, timeUpSeen: false, queue: [{ line: 'intro', grants: [] }],
  };
}
// ---- timer -------------------------------------------------------------------
export const elapsed = (s: Session, now: number) => s.elapsed + (s.since === null ? 0 : Math.max(0, now - s.since));
export const pause = (s: Session, now: number): Session => ({ ...s, elapsed: elapsed(s, now), since: null });
export const resume = (s: Session, now: number): Session => (s.since !== null || s.ending ? s : { ...s, since: now });
export function remaining(ep: Episode, s: Session, now: number): number | null {
  const m = ep.timers.find(t => t.id === s.timerMode)?.minutes ?? null;
  return m === null ? null : Math.max(0, m * 60000 - elapsed(s, now));
}
// ---- graph ------------------------------------------------------------------
export const mission = (ep: Episode, id: string): Mission => {
  const m = ep.missions.find(x => x.id === id); if (!m) throw new Error(`Unknown mission ${id}`); return m;
};
export const available = (ep: Episode, s: Session): Mission[] =>
  ep.missions.filter(m => !s.solved.includes(m.id) && m.requires.every(r => s.solved.includes(r)));
export const currentStage = (m: Mission, s: Session): Stage => m.stages[Math.min(s.stage[m.id] ?? 0, m.stages.length - 1)];
export const missionsDone = (ep: Episode, s: Session) => ep.missions.every(m => s.solved.includes(m.id));
export const choicePending = (ep: Episode, s: Session) =>
  s.solved.includes(ep.narrative.choice.after) && !s.flags[ep.narrative.choice.flag];
export const reachableEndings = (ep: Episode, s: Session) =>
  ep.endings.filter(e => e.requires.every(r => s.solved.includes(r)) && (!e.flag || s.flags[e.flag.name] === e.flag.value));

// ---- actions ------------------------------------------------------------------
export type SealResult = 'ok' | 'asleep' | 'unknown';
/** The three digits printed outside the envelope prove that the right one was found. */
export function confirmSeal(ep: Episode, s: Session, missionId: string, seal: string): { s: Session; result: SealResult; envelope?: string } {
  const code = seal.replace(/\D/g, ''); const m = mission(ep, missionId);
  if (!available(ep, s).some(x => x.id === missionId)) return { s, result: 'unknown' };
  if (ep.envelopes[m.envelope].seal === code)
    return { s: s.found.includes(m.id) ? s : { ...s, found: [...s.found, m.id] }, result: 'ok' };
  const other = Object.entries(ep.envelopes).find(([, e]) => e.seal === code);
  return other ? { s, result: 'asleep', envelope: other[1].name } : { s, result: 'unknown' };
}
export function submit(ep: Episode, s: Session, missionId: string, answer: Submission, now: number): { s: Session; correct: boolean; feedback?: string } {
  const m = mission(ep, missionId);
  if (!s.found.includes(m.id) || !available(ep, s).some(x => x.id === m.id)) return { s, correct: false, feedback: 'Această misiune nu este activă.' };
  const st = currentStage(m, s); const key = `${m.id}/${st.id}`;
  if (!check(st.answer, answer))
    return { s: { ...s, attempts: { ...s.attempts, [key]: (s.attempts[key] ?? 0) + 1 } }, correct: false, feedback: feedbackFor(st.answer, st.feedback, answer) };
  const next = (s.stage[m.id] ?? 0) + 1; const done = next >= m.stages.length;
  const n: Session = { ...s, stage: { ...s.stage, [m.id]: next }, queue: [...s.queue] };
  if (!done) { if (st.midline) n.queue.push({ line: st.midline, grants: [] }); return { s: n, correct: true }; }
  n.solved = [...s.solved, m.id]; n.solvedAt = { ...s.solvedAt, [m.id]: elapsed(s, now) };
  n.artifacts = [...new Set([...s.artifacts, ...m.grants])];
  n.queue.push({ line: m.outro, grants: m.grants });
  return { s: n, correct: true };
}
export function takeHint(ep: Episode, s: Session, missionId: string): Session {
  const key = `${missionId}/${currentStage(mission(ep, missionId), s).id}`;
  return { ...s, hints: { ...s.hints, [key]: Math.min(3, (s.hints[key] ?? 0) + 1) } };
}
export const takePlaceHint = (s: Session, missionId: string): Session =>
  ({ ...s, placeHints: { ...s.placeHints, [missionId]: Math.min(2, (s.placeHints[missionId] ?? 0) + 1) } });
export const dismissLine = (s: Session): Session => ({ ...s, queue: s.queue.slice(1) });
export const choose = (ep: Episode, s: Session, option: string): Session =>
  ep.narrative.choice.options.some(o => o.id === option) ? { ...s, flags: { ...s.flags, [ep.narrative.choice.flag]: option } } : s;
export function submitOptional(ep: Episode, s: Session, answer: string): { s: Session; correct: boolean; feedback?: string } {
  const o = ep.optional; if (!s.solved.includes(o.after)) return { s, correct: false };
  return check(o.answer, answer) ? { s: { ...s, optionalDone: true }, correct: true } : { s, correct: false, feedback: feedbackFor(o.answer, o.feedback, answer) };
}
export const nameEcho = (ep: Episode, s: Session, name: string): Session =>
  s.optionalDone && name.trim() ? { ...s, echoName: name.trim().slice(0, ep.optional.input.maxLength) } : s;
export function finish(ep: Episode, s: Session, ending: string, now: number): Session {
  if (s.ending || !missionsDone(ep, s) || !reachableEndings(ep, s).some(e => e.id === ending)) return s;
  return { ...pause(s, now), ending };
}
export const fillLine = (text: string, s: Session) => text.replaceAll('{ecou}', s.echoName || 'Ecoul');
export const totalHints = (s: Session) => Object.values(s.hints).reduce((a, b) => a + b, 0);

// ---- saving --------------------------------------------------------------------
export function restore(ep: Episode, raw: string | null): Session | null {
  if (!raw) return null;
  try {
    const s = JSON.parse(raw) as Session; const ids = new Set(ep.missions.map(m => m.id));
    if (s.v !== 3 || s.episode !== ep.id || !Number.isFinite(s.elapsed) || (s.since !== null && !Number.isFinite(s.since))) return null;
    if (![s.solved, s.found, s.artifacts, s.queue, s.players].every(Array.isArray)) return null;
    if (![s.stage, s.hints, s.placeHints, s.attempts, s.places, s.flags, s.solvedAt].every(x => x && typeof x === 'object')) return null;
    if (![...s.solved, ...s.found].every(i => ids.has(i)) || !s.queue.every(q => ep.narrative.lines[q.line])) return null;
    return s;
  } catch { return null; }
}

/** A short refresh keeps the clock running. If the app was closed for a long time, the clock stops at the last sign of life. */
export const AWAY = 10 * 60000;
export function wakeUp(s: Session, lastSeen: number, now: number): Session {
  return s.since !== null && Number.isFinite(lastSeen) && lastSeen >= s.since && now - lastSeen > AWAY ? pause(s, lastSeen) : s;
}
