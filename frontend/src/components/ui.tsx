import { useEffect, useRef, useState, type ReactNode } from 'react';
import glyphs from '../art/glyphs.json'; import stars from '../art/constellations.json';
import { playLine, stop } from '../audio'; import type { Episode } from '@engine';
export function Glyph({ name, size = 34 }: { name: string; size?: number }) {
  const g = (glyphs as unknown as Record<string, [string, string][]>)[name];
  return <svg className="glyph" width={size} height={size} viewBox="-11 -11 22 22" aria-hidden="true">{g?.map(([t, d], i) =>
    <path key={i} d={d} fill={t === 'f' ? 'currentColor' : 'none'} stroke="currentColor" strokeWidth={t === 'f' ? .4 : 1.5} strokeLinecap="round" strokeLinejoin="round" />)}</svg>;
}
export function Constellation({ name, size = 120 }: { name: string; size?: number }) {
  const [pts, lines] = (stars as unknown as Record<string, [number[][], number[][]]>)[name];
  return <svg className="constellation" width={size} height={size} viewBox="-12 -12 24 24" aria-hidden="true">
    <circle r="11.4" className="orbit" />{lines.map(([a, b], i) => <line key={i} x1={pts[a][0] * .8} y1={pts[a][1] * .8} x2={pts[b][0] * .8} y2={pts[b][1] * .8} />)}
    {pts.map(([x, y], i) => <circle key={i} cx={x * .8} cy={y * .8} r={i % 3 ? .42 : .7} className="star" />)}</svg>;
}
/** A spoken message: always readable, playable on request. */
export function Voice({ ep, id, text, auto = false }: { ep: Episode; id: string; text: string; auto?: boolean }) {
  const line = ep.narrative.lines[id]; const who = ep.narrative.voices[line.voice]; const [st, set] = useState<'idle' | 'on' | 'read'>('idle');
  const live = useRef(true); const go = async () => { set('on'); const r = await playLine(ep, id, text); if (live.current) set(r === 'read' ? 'read' : 'idle'); };
  useEffect(() => { live.current = true; if (auto) void go(); return () => { live.current = false; stop(); }; }, [id]); // eslint-disable-line
  return <blockquote className={`voice ${line.voice}`}><p>{text}</p><footer><span>{id.endsWith('mid') || id.endsWith('out') || id.startsWith('m') || id === 'intro' ? who.name : who.name}</span>
    {st === 'on' ? <button className="quiet" onClick={() => { stop(); set('idle'); }}>Oprește vocea</button> : <button className="quiet" onClick={go}>Ascultă</button>}</footer>
    {st === 'read' && <small role="status">Dispozitivul nu are o voce în română. Citiți mesajul cu voce tare, pe rând.</small>}</blockquote>;
}
export function Dialog({ title, children, onClose }: { title: string; children: ReactNode; onClose?: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => { const d = ref.current!; const back = document.activeElement as HTMLElement | null; if (!d.open) d.showModal(); return () => { d.close(); back?.focus?.(); }; }, []);
  return <dialog ref={ref} aria-label={title} onCancel={e => { e.preventDefault(); onClose?.(); }}><h2>{title}</h2>{children}</dialog>;
}
export function Confirm({ title, body, yes, no = 'Înapoi', onYes, onNo }: { title: string; body: string; yes: string; no?: string; onYes: () => void; onNo: () => void }) {
  return <Dialog title={title} onClose={onNo}><p>{body}</p><div className="row"><button className="main" onClick={onYes}>{yes}</button><button onClick={onNo}>{no}</button></div></Dialog>;
}
