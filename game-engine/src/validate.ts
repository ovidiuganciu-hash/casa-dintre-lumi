import { check, normalize } from './answers';
import type { Episode, Stage } from './types';
/** Returns a list of problems; an empty list means the episode can be played to every ending. */
export function validateEpisode(ep: Episode): string[] {
  const e: string[] = []; const ids = ep.missions.map(m => m.id);
  const dup = (l: string[], what: string) => l.forEach((x, i) => { if (l.indexOf(x) !== i) e.push(`duplicate ${what}: ${x}`); });
  dup(ids, 'mission'); dup(ep.missions.map(m => m.envelope), 'envelope use'); dup(Object.values(ep.envelopes).map(x => x.seal), 'seal');
  const lines = ep.narrative.lines; const needLine = (l: string | undefined, at: string) => { if (!l || !lines[l]) e.push(`${at}: missing line ${l}`); };
  const stage = (s: Pick<Stage, 'answer' | 'hints' | 'feedback' | 'prompt'>, at: string) => {
    if (s.hints?.length !== 3 || s.hints.some(h => !h.trim())) e.push(`${at}: needs 3 hints`);
    if (!s.feedback?.default || !s.prompt) e.push(`${at}: needs prompt and feedback`);
    const a = s.answer;
    if ('options' in a) {
      const o = a.options.map(x => x.id); dup(o, `option in ${at}`);
      for (const v of Array.isArray(a.value) ? a.value : [a.value]) if (!o.includes(v)) e.push(`${at}: value ${v} is not an option`);
      if (a.type === 'choices' && a.slots.length !== a.value.length) e.push(`${at}: slots and value differ`);
    }
    if (a.type === 'text' && !a.accept.length) e.push(`${at}: no accepted answer`);
    for (const k of Object.keys(s.feedback?.near ?? {})) {
      if (check(a, a.type === 'sequence' || a.type === 'choices' ? k.split(',') : k)) e.push(`${at}: feedback key ${k} is a correct answer`);
    }
    // the first two hints must not give a word answer away
    const words = a.type === 'text' ? [a.accept[0]] : a.type === 'texts' ? a.fields.map(f => f.accept[0]) : [];
    s.hints?.slice(0, 2).forEach((h, i) => words.forEach(w => { if (new RegExp(`\\b${normalize(w)}\\b`).test(normalize(h))) e.push(`${at}: hint ${i + 1} contains the answer`); }));
    words.forEach(w => { if (new RegExp(`\\b${normalize(w)}\\b`).test(normalize(s.prompt))) e.push(`${at}: prompt contains the answer`); });
  };
  for (const m of ep.missions) {
    if (!ep.envelopes[m.envelope]) e.push(`${m.id}: unknown envelope ${m.envelope}`);
    for (const r of m.requires) if (!ids.includes(r)) e.push(`${m.id}: unknown requirement ${r}`);
    for (const g of m.grants) if (!ep.artifacts[g]) e.push(`${m.id}: unknown artifact ${g}`);
    needLine(m.intro, m.id); needLine(m.outro, m.id); if (!m.stages.length) e.push(`${m.id}: no stages`);
    m.stages.forEach(s => { stage(s, `${m.id}/${s.id}`); if (s.midline) needLine(s.midline, m.id); });
  }
  stage(ep.optional, 'optional');
  // reachability doubles as cycle detection
  const done = new Set<string>(); for (let grew = true; grew;) { grew = false; for (const m of ep.missions) if (!done.has(m.id) && m.requires.every(r => done.has(r))) { done.add(m.id); grew = true; } }
  for (const i of ids) if (!done.has(i)) e.push(`${i}: unreachable (circular or missing requirement)`);
  const got = new Set([...ep.startArtifacts, ...ep.missions.flatMap(m => m.grants)]);
  for (const a of Object.keys(ep.artifacts)) if (!got.has(a)) e.push(`artifact ${a} can never be obtained`);
  if (ep.endings.length < 2) e.push('needs two endings');
  for (const x of ep.endings) { const t = ep.narrative.endings[x.id]; if (!t) e.push(`ending ${x.id}: no text`); else needLine(t.line, `ending ${x.id}`); x.requires.forEach(r => { if (!ids.includes(r)) e.push(`ending ${x.id}: unknown requirement ${r}`); }); }
  for (const id of ['intro', 'timp', 'alegere', 'epilog']) needLine(id, 'episode');
  if (!ids.includes(ep.narrative.choice.after)) e.push('choice: unknown mission');
  const loc = ep.locations.locations.map(l => l.id); dup(loc, 'location'); dup(Object.values(ep.locations.defaults), 'default place');
  for (const k of Object.keys(ep.envelopes)) if (!loc.includes(ep.locations.defaults[k])) e.push(`envelope ${k}: no default place`);
  // location riddles must not name a later answer
  const secrets = ep.missions.flatMap(m => m.stages.flatMap(s => s.answer.type === 'text' ? [s.answer.accept[0]] : s.answer.type === 'texts' ? s.answer.fields.map(f => f.accept[0]) : []));
  for (const l of ep.locations.locations) for (const s of secrets) if (new RegExp(`\\b${normalize(s)}\\b`).test(normalize(l.riddle))) e.push(`location ${l.id}: riddle contains the answer ${s}`);
  return e;
}
