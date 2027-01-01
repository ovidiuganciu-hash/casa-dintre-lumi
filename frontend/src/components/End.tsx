import { useState } from 'react'; import { fillLine, totalHints, type Episode, type Session } from '@engine'; import { Confirm, Voice } from './ui'; import win from '../art/window.svg?raw';
const uri = `data:image/svg+xml,${encodeURIComponent(win)}`;
export function End({ ep, s, onReset }: { ep: Episode; s: Session; onReset: () => void }) {
  const t = ep.narrative.endings[s.ending!]; const e = ep.endings.find(x => x.id === s.ending)!; const [ask, setAsk] = useState(false); const [epi, setEpi] = useState(false);
  const min = Math.round(s.elapsed / 60000); const date = new Date(s.startedAt).toLocaleDateString('ro-RO', { day: 'numeric', month: 'long', year: 'numeric' }); const tries = Object.values(s.attempts).reduce((a, b) => a + b, 0);
  return <main id="main" className={`end ${s.ending}`}><section className="sheet noprint"><img className="window" src={uri} alt="Fereastra refăcută, cu teiul înfrunzit" /><h1>{e.title}</h1><Voice ep={ep} id={t.line} text={fillLine(ep.narrative.lines[t.line].text, s)} auto />
    <p>{t.echo[s.flags[ep.narrative.choice.flag]]}</p><h2>Ceva de păstrat</h2><p>{t.ritual}</p></section>
    <section className="cert" aria-label="Certificat"><p className="kicker">Ordinul Gardienilor</p><h2>{s.team || 'Familia voastră'}</h2>{s.players.length > 0 && <p className="names">{s.players.join(' · ')}</p>}<p>au găsit fereastra dispărută, au ascultat Ecoul până la capăt și au spus da împreună.</p>{s.echoName && <p>I-au dat Ecoului un nume: <b>{s.echoName}</b>.</p>}
      <dl><div><dt>Durată</dt><dd>{min} min</dd></div><div><dt>Misiuni</dt><dd>{s.solved.length} din {ep.missions.length}</dd></div><div><dt>Indicii</dt><dd>{totalHints(s)}</dd></div><div><dt>Încercări greșite</dt><dd>{tries}</dd></div></dl><p className="date">{date}</p></section>
    <section className="sheet noprint"><div className="row"><button className="main" onClick={() => window.print()}>Tipăriți certificatul</button><button onClick={() => setEpi(true)} disabled={epi}>Încă o bătaie în ușă</button><button onClick={() => setAsk(true)}>Jucați din nou</button></div>{epi && <Voice ep={ep} id="epilog" text={ep.narrative.lines.epilog.text} auto />}
      <details><summary>Timpul fiecărei misiuni</summary><ul>{ep.missions.map(m => <li key={m.id}>{m.title}: rezolvată la minutul {Math.round((s.solvedAt[m.id] ?? 0) / 60000)}</li>)}</ul></details></section>
    {ask && <Confirm title="Jucăm din nou?" body="Raportul și numele se șterg de pe acest dispozitiv." yes="Da, de la capăt" onYes={onReset} onNo={() => setAsk(false)} />}</main>;
}
