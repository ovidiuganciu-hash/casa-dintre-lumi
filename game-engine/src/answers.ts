import type { AnswerSpec, Feedback, Submission } from './types';

/** Lower-case, strip diacritics (both comma and cedilla forms), punctuation and repeated spaces. */
export function normalize(v: string): string {
  return v.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim();
}
const tight = (v: string) => normalize(v).replace(/ /g, '');
const list = (s: Submission) => (Array.isArray(s) ? s : [s]);
const same = (a: string[], b: string[]) => a.length === b.length && a.every((x, i) => x === b[i]);

export function isComplete(spec: AnswerSpec, s: Submission): boolean {
  const l = list(s);
  switch (spec.type) {
    case 'texts': return l.length === spec.fields.length && l.every(x => tight(x ?? '') !== '');
    case 'choices': return l.length === spec.slots.length && Array.from(l).every(Boolean);
    case 'sequence': case 'directions': return l.length === spec.value.length;
    case 'code': return l[0].replace(/\D/g, '').length === spec.value.length;
    default: return tight(l[0] ?? '') !== '';
  }
}
export function check(spec: AnswerSpec, s: Submission): boolean {
  const l = list(s);
  switch (spec.type) {
    case 'text': return spec.accept.some(a => tight(a) === tight(l[0] ?? ''));
    case 'code': return (l[0] ?? '').replace(/\s/g, '') === spec.value;       // strings keep leading zeros
    case 'texts': return l.length === spec.fields.length && spec.fields.every((f, i) => f.accept.some(a => tight(a) === tight(l[i])));
    case 'choice': return l[0] === spec.value;
    default: return same(l, spec.value as string[]);
  }
}
/** Contextual message for a wrong answer; never contains the solution. */
export function feedbackFor(spec: AnswerSpec, fb: Feedback, s: Submission): string {
  const key = list(s).join(',');
  for (const [k, msg] of Object.entries(fb.near ?? {})) if (k === key || (spec.type === 'text' && tight(k) === tight(key))) return msg;
  return fb.default;
}
