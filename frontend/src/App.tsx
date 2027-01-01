import { useCallback, useEffect, useState } from 'react';
import { assignPlaces, createSession, restore, resume, wakeUp, type Episode, type Session } from '@engine';
import { shelf } from './episode'; import { Prep } from './components/Prep'; import { Game } from './components/Game'; import { End } from './components/End'; import { Confirm } from './components/ui'; import { hasRomanianVoice, playEffect, settings } from './audio';
import cover from './art/cover.svg?raw'; import symbol from './art/symbol.svg?raw';
const art = (s: string) => `data:image/svg+xml,${encodeURIComponent(s)}`;
const KEY = (ep: Episode) => `casa-dintre-lumi/${ep.id}`; const PLACES = (ep: Episode) => `${KEY(ep)}/locuri`;
const SEEN = (ep: Episode) => `${KEY(ep)}/vazut`; const read = (k: string) => { try { return localStorage.getItem(k); } catch { return null; } };
const readPlaces = (ep: Episode): Record<string, string> | null => { try { const p = JSON.parse(read(PLACES(ep)) ?? 'null'); const ok = new Set(ep.locations.locations.map(l => l.id)); return p && Object.keys(ep.envelopes).every(k => ok.has(p[k])) ? p : null; } catch { return null; } };
try { Object.assign(settings, JSON.parse(read('casa-sunet') ?? '{}')); } catch { /* ignore */ }
function Start({ ep, places, onStart, onBack }: { ep: Episode; places: Record<string, string> | null; onStart: (o: { team: string; players: string[]; timerMode: string }) => void; onBack: () => void }) {
  const [team, setTeam] = useState(''); const [p, setP] = useState(['', '', '']); const [mode, setMode] = useState('standard'); const [snd, setSnd] = useState('');
  return <section className="sheet"><h1>Înainte de prima bătaie</h1>{!places && <p className="note">Nu ați trecut prin pregătire în aplicație, așa că folosim locurile din Ghidul de amplasare tipărit.</p>}<ol className="before"><li>Citiți cu voce tare scrisoarea Nerei din cutie.</li><li>Puneți pe masă cutia, capacul ei și un creion.</li><li>Lăsați plicurile sigilate acolo unde sunt ascunse.</li></ol>
    <label className="field"><span>Numele echipei (opțional)</span><input value={team} maxLength={40} onChange={e => setTeam(e.target.value)} autoComplete="off" /></label>
    <div className="three">{p.map((v, i) => <label className="field" key={i}><span>Prenume {i + 1}</span><input value={v} maxLength={20} onChange={e => setP(p.map((x, k) => (k === i ? e.target.value : x)))} autoComplete="off" /></label>)}</div><p className="note">Numele rămân numai pe acest dispozitiv.</p>
    <fieldset><legend>Timp</legend><div className="modes" role="radiogroup" aria-label="Timp">{ep.timers.map(t => <button key={t.id} role="radio" aria-checked={mode === t.id} onClick={() => setMode(t.id)}><b>{t.label}</b><span>{t.note}</span></button>)}</div></fieldset>
    <div className="row"><button onClick={async () => { const ok = await playEffect('semnal'); setSnd(ok ? (hasRomanianVoice() ? 'Dacă ați auzit trei bătăi, totul e pregătit.' : 'Dacă ați auzit trei bătăi, e bine. Dispozitivul nu are voce în română, deci veți citi mesajele cu voce tare.') : 'Sunetul nu pornește aici. Jocul are transcriere pentru fiecare sunet.'); }}>Probă de sunet</button><small role="status">{snd}</small></div>
    <div className="row"><button className="main" onClick={() => onStart({ team, players: p, timerMode: mode })}>Începem aventura</button><button onClick={onBack}>Înapoi</button></div></section>;
}
export function App() {
  const ep = shelf[0].episode!; const [s, set] = useState<Session | null>(() => { const x = restore(ep, read(KEY(ep))); return x && wakeUp(x, Number(read(SEEN(ep)) ?? NaN), Date.now()); }); const [places, setPlaces] = useState(() => readPlaces(ep));
  const [view, setView] = useState<'home' | 'prep' | 'start' | 'play'>('home'); const [saved, setSaved] = useState(true); const [fresh, setFresh] = useState(false);
  useEffect(() => { try { if (s) localStorage.setItem(KEY(ep), JSON.stringify(s)); else localStorage.removeItem(KEY(ep)); setSaved(true); } catch { setSaved(false); } }, [s, ep]);
  useEffect(() => { if (!s || s.since === null) return; const beat = () => { try { localStorage.setItem(SEEN(ep), String(Date.now())); } catch { /* storage off */ } }; beat(); const i = setInterval(beat, 5000); return () => clearInterval(i); }, [s?.since, ep]); // eslint-disable-line
  useEffect(() => { window.scrollTo(0, 0); }, [view]);
  const up = useCallback((f: (x: Session) => Session) => set(x => (x ? f(x) : x)), []); const reset = () => { set(null); setView('home'); };
  let body;
  if (view === 'play' && s) body = s.ending ? <End ep={ep} s={s} onReset={reset} /> : <Game ep={ep} s={s} up={up} onReset={reset} />;
  else if (view === 'prep') body = <main id="main"><Prep ep={ep} onBack={() => setView('home')} onDone={p => { setPlaces(p); try { localStorage.setItem(PLACES(ep), JSON.stringify(p)); } catch { /* storage off */ } setView('start'); }} /></main>;
  else if (view === 'start') body = <main id="main"><Start ep={ep} places={places} onBack={() => setView('home')} onStart={o => { set(createSession(ep, { ...o, now: Date.now(), places: places ?? assignPlaces(ep, ep.locations.locations.map(l => l.id))! })); setView('play'); }} /></main>;
  else body = <main id="main" className="home"><div className="cover"><img src={art(cover)} alt="O casă cu ferestre aprinse sub lună. Lângă ea plutește conturul unei ferestre." /><div className="brand"><img src={art(symbol)} alt="" width="76" height="76" /><h1>{ep.series}</h1><p>{ep.title}</p></div></div>
    <div className="shelf">{s && <button className="main" onClick={() => { if (!s.ending) up(x => resume(x, Date.now())); setView('play'); }}>{s.ending ? 'Revedeți finalul' : 'Continuați aventura'}</button>}
      {!s && <button className="main" onClick={() => setView('prep')}>Pregătim casa</button>}<button onClick={() => (s ? setFresh(true) : setView('start'))}>{s ? 'Aventură nouă' : 'Plicurile sunt deja ascunse'}</button>
      <ul>{shelf.map(x => <li key={x.number} className={x.episode ? 'on' : ''}><b>Episodul {x.number}: {x.title}</b><span>{x.note}</span></li>)}</ul><p className="note">Fără cont, fără reclame. Progresul se păstrează numai pe acest dispozitiv.</p></div>
    {fresh && <Confirm title="Începem din nou?" body="Aventura salvată se șterge de pe acest dispozitiv." yes="Da, o luăm de la capăt" onYes={() => { setFresh(false); reset(); }} onNo={() => setFresh(false)} />}</main>;
  return <>{!saved && <p className="storage" role="alert">Browserul nu permite salvarea. Nu închideți această filă până la final.</p>}{body}</>;
}
