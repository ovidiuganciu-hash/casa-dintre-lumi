import { useEffect, useState } from 'react';
import { available, choicePending, choose, confirmSeal, currentStage, dismissLine, elapsed, fillLine, finish, missionsDone, nameEcho, pause, reachableEndings, remaining, resume, submit, submitOptional, takeHint, takePlaceHint, totalHints, type Episode, type Mission, type Session, type SoundSpec } from '@engine';
import { Answer } from './Answer'; import { Confirm, Constellation, Dialog, Glyph, Voice } from './ui'; import { playEffect, settings, applyVolume, stop } from '../audio'; import timing from '../../../audio/effects/timing.json';
type Up = (f: (s: Session) => Session) => void;
const mmss = (ms: number) => { const t = Math.ceil(ms / 1000); return `${String(Math.floor(t / 60)).padStart(2, '0')}:${String(t % 60).padStart(2, '0')}`; };
export function Clock({ ep, s }: { ep: Episode; s: Session }) {
  const [, tick] = useState(0); useEffect(() => { const i = setInterval(() => tick(x => x + 1), 500); return () => clearInterval(i); }, []);
  const r = remaining(ep, s, Date.now()); return <span className="clock" role="timer" aria-label={r === null ? 'Timp petrecut' : 'Timp rămas'}>{mmss(r ?? elapsed(s, Date.now()))}</span>;
}
function Sound({ sound }: { sound: SoundSpec }) {
  const [msg, set] = useState(''); const [show, setShow] = useState(false); const [lit, setLit] = useState(false); const [timers, setT] = useState<number[]>([]);
  const marks = (timing as Record<string, number[]>)[sound.id] ?? [];
  useEffect(() => () => timers.forEach(clearTimeout), [timers]);
  const lights = () => { timers.forEach(clearTimeout); stop(); setT(marks.flatMap(t => [window.setTimeout(() => setLit(true), t * 1000), window.setTimeout(() => setLit(false), t * 1000 + 190)])); };
  return <div className="sound"><div className="row"><button onClick={async () => { set(''); const ok = await playEffect(sound.id); if (!ok) { set('Sunetul nu a pornit. Îl puteți citi mai jos.'); setShow(true); } else if (settings.muted) set('Sunetul este oprit din setări.'); }}>{sound.label}</button>
    <button className="quiet" onClick={lights}>Arată-l ca lumină</button><i className={`lamp ${lit ? 'lit' : ''}`} aria-hidden="true" /><button className="quiet" aria-expanded={show} onClick={() => setShow(!show)}>Transcriere</button></div>{msg && <small role="status">{msg}</small>}{show && <p className="note">{sound.transcript}</p>}</div>;
}
function Hints({ hints, n, take }: { hints: string[]; n: number; take: () => void }) {
  const [ask, setAsk] = useState(false);
  return <div className="hints">{hints.slice(0, n).map((h, i) => <p key={i} className="hint"><b>{['Un semn', 'O cale', 'Soluția'][i]}</b>{h}</p>)}
    {n < 3 && <button className="quiet" onClick={() => (n === 2 ? setAsk(true) : take())}>{['Casa ne poate ajuta?', 'Mai avem nevoie de ajutor', 'Arată soluția'][n]}</button>}
    {ask && <Confirm title="Arătăm soluția?" body="Următorul indiciu spune răspunsul întreg. Puteți și să faceți o pauză și să mai priviți o dată împreună." yes="Da, arată" no="Mai încercăm" onYes={() => { setAsk(false); take(); }} onNo={() => setAsk(false)} />}</div>;
}
function Search({ ep, s, m, up }: { ep: Episode; s: Session; m: Mission; up: Up }) {
  const e = ep.envelopes[m.envelope]; const l = ep.locations.locations.find(x => x.id === s.places[m.envelope])!; const n = s.placeHints[m.id] ?? 0; const [msg, set] = useState('');
  return <div><div className="find"><Constellation name={m.envelope} /><div><p className="kicker">Căutați plicul</p><h2>{e.name}</h2><p className="riddle">{l.riddle}</p></div></div>
    {n > 0 && <p className="hint"><b>Mai aproape</b>{l.hint}</p>}{n > 1 && <p className="hint"><b>Locul</b>Uitați-vă {l.primary} sau {l.alternative}.</p>}
    {n < 2 && <button className="quiet" onClick={() => up(x => takePlaceHint(x, m.id))}>{n ? 'Arată locul' : 'Nu găsim locul'}</button>}
    <p>L-ați găsit? Scrieți cele trei cifre de pe el.</p>
    <Answer key={m.id + 'seal'} spec={{ type: 'code', value: '000' }} label="Cifrele de pe plic" onSubmit={v => { const r = confirmSeal(ep, s, m.id, v as string); if (r.result === 'ok') up(x => confirmSeal(ep, x, m.id, v as string).s); else set(r.result === 'asleep' ? `Acesta este ${r.envelope} și încă nu l-a chemat nimeni. Lăsați-l sigilat la locul lui.` : 'Casa nu cunoaște cifrele acestea. Mai citiți-le o dată.'); }} />
    <p className="wrong" role="alert">{msg}</p></div>;
}
function Play({ ep, s, m, up }: { ep: Episode; s: Session; m: Mission; up: Up }) {
  const st = currentStage(m, s); const key = `${m.id}/${st.id}`; const [msg, set] = useState(''); useEffect(() => set(''), [key]);
  return <div>{m.sound && <Sound sound={m.sound} />}<h3 className="ask">{st.prompt}</h3>
    <Answer key={key} spec={st.answer} onSubmit={a => { const r = submit(ep, s, m.id, a, Date.now()); if (!r.correct) { set(r.feedback!); void playEffect('gresit'); } up(x => submit(ep, x, m.id, a, Date.now()).s); }} />
    <p className="wrong" role="alert">{msg}</p><Hints key={key + 'h'} hints={st.hints} n={s.hints[key] ?? 0} take={() => up(x => takeHint(ep, x, m.id))} /></div>;
}
function Optional({ ep, s, up, skip }: { ep: Episode; s: Session; up: Up; skip: () => void }) {
  const o = ep.optional; const [msg, set] = useState(''); const [n, setN] = useState(0); const [name, setName] = useState('');
  if (s.optionalDone) return <section className="sheet"><Glyph name="ecou" size={60} /><h1>{o.input.label}</h1><p>Nimeni nu l-a întrebat vreodată cum îl cheamă. Alegeți împreună.</p>
    <form className="answer" onSubmit={e => { e.preventDefault(); up(x => nameEcho(ep, x, name)); }}><label className="field"><span>Numele</span><input maxLength={o.input.maxLength} value={name} onChange={e => setName(e.target.value)} autoComplete="off" /></label><button className="main" disabled={!name.trim()}>Așa îl cheamă</button></form></section>;
  return <section className="sheet"><h1>{o.title}</h1><p>{o.prompt}</p><Answer spec={o.answer} onSubmit={a => { const r = submitOptional(ep, s, a as string); if (r.correct) up(x => submitOptional(ep, x, a as string).s); else set(r.feedback!); }} /><p className="wrong" role="alert">{msg}</p>
    <Hints hints={o.hints} n={n} take={() => setN(n + 1)} /><hr /><button onClick={skip}>Mergem la ultima ușă</button></section>;
}
function Final({ ep, s, up }: { ep: Episode; s: Session; up: Up }) {
  const [pick, setPick] = useState<string | null>(null); const [yes, setYes] = useState([false, false, false]);
  useEffect(() => { if (pick && yes.every(Boolean)) { const t = setTimeout(() => up(x => finish(ep, x, pick, Date.now())), 900); return () => clearTimeout(t); } }, [pick, yes, ep, up]);
  const names = [0, 1, 2].map(i => s.players[i] || ['Primul da', 'Al doilea da', 'Al treilea da'][i]);
  return <section className="sheet"><h1>Ultima ușă</h1><Voice ep={ep} id="alegere" text={fillLine(ep.narrative.lines.alegere.text, s)} />
    {reachableEndings(ep, s).map(e => { const t = ep.narrative.endings[e.id]; return <button key={e.id} className="card" aria-pressed={pick === e.id} onClick={() => { setPick(e.id); setYes([false, false, false]); }}><b>{t.option}</b><span>{fillLine(t.promise, s)}</span></button>; })}
    {pick && <><p>Dacă sunteți toți de acord, fiecare pune degetul pe urma lui.</p><div className="prints">{names.map((n, i) => <button key={i} aria-pressed={yes[i]} onClick={() => setYes(yes.map((y, k) => (k === i ? !y : y)))}><svg viewBox="-12 -14 24 28" width={i === 2 ? 58 : 82} aria-hidden="true">{[0, 1, 2, 3, 4].map(k => <path key={k} d={`M${-9 + k * 2} ${11 - k}C${-10 + k * 2} ${-13 + k * 2.6} ${10 - k * 2} ${-13 + k * 2.6} ${9 - k * 2} ${11 - k}`} />)}</svg><span>{yes[i] ? 'Da' : n}</span></button>)}</div></>}</section>;
}
export function Game({ ep, s, up, onReset }: { ep: Episode; s: Session; up: Up; onReset: () => void }) {
  const open = available(ep, s); const [sel, setSel] = useState(open[0]?.id); const m = open.find(x => x.id === sel) ?? open[0];
  const [bag, setBag] = useState(false); const [set, setSet] = useState(false); const [ask, setAsk] = useState(false); const [skip, setSkip] = useState(false); const [vol, setVol] = useState({ ...settings }); const [reply, setReply] = useState('');
  const paused = s.since === null; const head = s.queue[0]; const late = remaining(ep, s, Date.now()) === 0 && !s.timeUpSeen;
  const [, tick] = useState(0); useEffect(() => { const i = setInterval(() => tick(x => x + 1), 1000); return () => clearInterval(i); }, []);
  useEffect(() => { document.getElementById('main')?.focus(); window.scrollTo(0, 0); }, [head?.line, m?.id, s.found.length]);
  const sound = (v: typeof vol) => { Object.assign(settings, v); applyVolume(); setVol(v); try { localStorage.setItem('casa-sunet', JSON.stringify(v)); } catch { /* storage off */ } };
  let view; const ch = ep.narrative.choice;
  if (head) view = <section className="sheet"><Voice key={head.line} ep={ep} id={head.line} text={fillLine(ep.narrative.lines[head.line].text, s)} auto />{head.grants.length > 0 && <ul className="got">{head.grants.map(g => <li key={g}><Glyph name={ep.artifacts[g].glyph} size={42} /><div><b>{ep.artifacts[g].name}</b><span>{ep.artifacts[g].note}</span></div></li>)}</ul>}<button className="main" onClick={() => up(dismissLine)}>Mergem mai departe</button></section>;
  else if (choicePending(ep, s) || reply) view = <section className="sheet">{reply ? <><blockquote className="voice ecou"><p>{reply}</p><footer><span>Ecoul</span></footer></blockquote><button className="main" onClick={() => setReply('')}>Mergem mai departe</button></> : <><h1>{ch.prompt}</h1>{ch.options.map(o => <button className="card" key={o.id} onClick={() => { setReply(o.reply); up(x => choose(ep, x, o.id)); }}><b>{o.label}</b></button>)}</>}</section>;
  else if (missionsDone(ep, s)) view = !s.echoName && !skip ? <Optional ep={ep} s={s} up={up} skip={() => setSkip(true)} /> : <Final ep={ep} s={s} up={up} />;
  else view = <section className="sheet">{open.length > 1 && <div className="tabs" role="tablist" aria-label="Misiuni deschise acum">{open.map(x => <button role="tab" aria-selected={x.id === m.id} key={x.id} onClick={() => setSel(x.id)}>{x.title}</button>)}</div>}{open.length > 1 && <p className="note">Două drumuri deodată. Vă puteți împărți sau le puteți face pe rând, în orice ordine.</p>}
    <p className="kicker">{ep.acts.find(a => a.id === m.act)?.title}</p><h1>{m.title}</h1><Voice key={m.id + 'voce'} ep={ep} id={m.intro} text={ep.narrative.lines[m.intro].text} />{s.found.includes(m.id) ? <Play key={m.id + 'joc'} ep={ep} s={s} m={m} up={up} /> : <Search key={m.id + 'cauta'} ep={ep} s={s} m={m} up={up} />}</section>;
  return <><header className="bar"><Clock ep={ep} s={s} /><span className="lights" role="img" aria-label={`${s.solved.length} din ${ep.missions.length} ferestre aprinse`}>{ep.missions.map(x => <i key={x.id} className={s.solved.includes(x.id) ? 'lit' : ''} />)}</span><nav><button onClick={() => setBag(true)}>Obiecte</button><button onClick={() => setSet(true)}>Meniu</button></nav></header>
    <main id="main" tabIndex={-1}>{view}</main>
    {paused && !set && !late && <Dialog title="Casa își ține respirația" onClose={() => up(x => resume(x, Date.now()))}><p>Timpul stă. Nimeni nu se mișcă, nici măcar Ecoul.</p><button className="main" onClick={() => up(x => resume(x, Date.now()))}>Continuăm</button></Dialog>}
    {late && <Dialog title="Ceasul din hol s-a oprit" onClose={() => up(x => ({ ...x, timeUpSeen: true }))}><Voice ep={ep} id="timp" text={ep.narrative.lines.timp.text} auto /><button className="main" onClick={() => up(x => ({ ...x, timeUpSeen: true }))}>Mergem mai departe</button></Dialog>}
    {bag && <Dialog title="Ce ați strâns" onClose={() => setBag(false)}><ul className="got">{s.artifacts.map(a => <li key={a}><Glyph name={ep.artifacts[a].glyph} size={38} /><div><b>{ep.artifacts[a].name}</b><span>{ep.artifacts[a].note}</span></div></li>)}</ul><button className="main" onClick={() => setBag(false)}>Închide</button></Dialog>}
    {set && <Dialog title="Meniu" onClose={() => setSet(false)}><p>{s.solved.length} din {ep.missions.length} misiuni · {totalHints(s)} indicii</p>
      <label className="check"><input type="checkbox" checked={!vol.muted} onChange={e => sound({ ...vol, muted: !e.target.checked })} /> Sunet pornit</label><label className="field"><span>Volum</span><input type="range" min="0" max="1" step="0.05" value={vol.volume} onChange={e => sound({ ...vol, volume: Number(e.target.value) })} /></label>
      <div className="col"><button className="main" onClick={() => setSet(false)}>Înapoi la joc</button><button onClick={() => { setSet(false); stop(); up(x => pause(x, Date.now())); }}>Pauză</button><button onClick={() => { setSet(false); setAsk(true); }}>Luați-o de la capăt</button></div></Dialog>}
    {ask && <Confirm title="Ștergem tot?" body="Progresul, indiciile și numele se șterg de pe acest dispozitiv. Nu se pot aduce înapoi." yes="Da, de la capăt" onYes={onReset} onNo={() => setAsk(false)} />}</>;
}
