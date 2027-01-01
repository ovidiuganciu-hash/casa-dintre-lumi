import { useState } from 'react'; import { isComplete, type AnswerSpec, type Submission, type Direction } from '@engine'; import { Glyph } from './ui';
const ARROWS: [Direction, string, string][] = [['sus', '↑', 'Sus'], ['jos', '↓', 'Jos'], ['stanga', '←', 'Stânga'], ['dreapta', '→', 'Dreapta']];
export function Answer({ spec, onSubmit, label = 'Răspunsul vostru' }: { spec: AnswerSpec; onSubmit: (s: Submission) => void; label?: string }) {
  const multi = spec.type === 'texts' ? spec.fields.length : spec.type === 'choices' ? spec.slots.length : 0;
  const [v, set] = useState<string[]>(multi ? Array(multi).fill('') : spec.type === 'sequence' || spec.type === 'directions' ? [] : ['']);
  const put = (i: number, x: string) => set(v.map((o, k) => (k === i ? x : o)));
  const ready = isComplete(spec, v); let body;
  if (spec.type === 'text' || spec.type === 'code') body = <label className="field"><span>{label}</span><input value={v[0]} onChange={e => put(0, e.target.value)} autoComplete="off" autoCapitalize="characters" spellCheck={false} inputMode={spec.type === 'code' ? 'numeric' : 'text'} /></label>;
  else if (spec.type === 'texts') body = spec.fields.map((f, i) => <label className="field" key={i}><span>{f.label}</span><input value={v[i]} onChange={e => put(i, e.target.value)} autoComplete="off" spellCheck={false} /></label>);
  else if (spec.type === 'choice') body = <div className="signs" role="radiogroup" aria-label={label}>{spec.options.map(o => <button type="button" role="radio" aria-checked={v[0] === o.id} key={o.id} onClick={() => put(0, o.id)}>{o.glyph && <Glyph name={o.glyph} size={44} />}<span>{o.label}</span></button>)}</div>;
  else if (spec.type === 'choices') body = spec.slots.map((s, i) => <fieldset key={s}><legend>{s}</legend><div className="chips" role="radiogroup" aria-label={s}>{spec.options.map(o => <button type="button" role="radio" aria-checked={v[i] === o.id} key={o.id} onClick={() => put(i, o.id)}>{o.label}</button>)}</div></fieldset>);
  else if (spec.type === 'sequence') body = <>
    <ol className="slots" aria-label="Ordinea aleasă">{spec.value.map((_, i) => { const o = spec.options.find(x => x.id === v[i]); return <li key={i}>{o ? <button type="button" aria-label={`Ia înapoi: ${o.label}`} onClick={() => set(v.filter((_, k) => k !== i))}><Glyph name={o.glyph!} size={36} /></button> : <span aria-hidden="true">{i + 1}</span>}</li>; })}</ol>
    <div className="signs small">{spec.options.map(o => <button type="button" key={o.id} disabled={v.includes(o.id)} onClick={() => set([...v, o.id])}><Glyph name={o.glyph!} /><span>{o.label}</span></button>)}</div></>;
  else body = <><p className="path" aria-live="polite">{v.map(x => ARROWS.find(a => a[0] === x)![1]).join(' ') || '·'}</p><div className="chips">{ARROWS.map(([d, a, n]) => <button type="button" aria-label={n} key={d} onClick={() => v.length < spec.value.length && set([...v, d])}>{a}</button>)}<button type="button" onClick={() => set(v.slice(0, -1))}>Șterge</button></div></>;
  return <form className="answer" onSubmit={e => { e.preventDefault(); if (ready) onSubmit(v.length === 1 && spec.type !== 'sequence' ? v[0] : v); }}>{body}<button className="main" disabled={!ready}>Spuneți-i casei</button></form>;
}
