import { useState } from 'react'; import { assignPlaces, shareOut, type Episode } from '@engine'; import { Constellation } from './ui';
export function Prep({ ep, onDone, onBack }: { ep: Episode; onDone: (p: Record<string, string>) => void; onBack: () => void }) {
  const all = ep.locations.locations; const need = Object.keys(ep.envelopes).length;
  const [have, setHave] = useState<string[]>(all.map(l => l.id)); const [step, setStep] = useState<'places' | 'how' | 'hide'>('places');
  const [hands, setHands] = useState<string[][]>([]); const [who, setWho] = useState(0); const [open, setOpen] = useState(false);
  const places = assignPlaces(ep, have);
  if (step === 'places') return <section className="sheet"><h1>Ce există la voi acasă?</h1><p>Scoateți locurile pe care nu le aveți. Avem nevoie de cel puțin {need}.</p>
    <div className="chips" role="group" aria-label="Locuri din casă">{all.map(l => <button key={l.id} aria-pressed={have.includes(l.id)} onClick={() => setHave(have.includes(l.id) ? have.filter(x => x !== l.id) : [...have, l.id])}>{l.label}</button>)}</div>
    <p className="note">{ep.locations.safety}</p>{!places && <p role="alert" className="wrong">Mai alegeți {need - have.length}.</p>}
    <div className="row"><button className="main" disabled={!places} onClick={() => setStep('how')}>Mai departe</button><button onClick={onBack}>Înapoi</button></div></section>;
  const begin = (n: number) => { setHands(shareOut(ep, n)); setWho(0); setOpen(false); setStep('hide'); };
  if (step === 'how') return <section className="sheet"><h1>Cine ascunde plicurile?</h1>
    <button className="card" onClick={() => begin(3)}><b>Le împărțim la trei</b><span>Fiecare ascunde trei plicuri, pe ascuns. Nimeni nu știe toate locurile.</span></button>
    <button className="card" onClick={() => begin(2)}><b>Le împărțim la doi</b><span>Al treilea caută tot.</span></button>
    <button className="card" onClick={() => begin(1)}><b>Le ascunde o singură persoană</b><span>La joc, îi lasă pe ceilalți să conducă și spune doar „cald” sau „rece”.</span></button>
    <div className="row"><button onClick={() => setStep('places')}>Înapoi</button></div></section>;
  const last = who === hands.length - 1;
  return <section className="sheet"><h1>{hands.length > 1 ? `Persoana ${who + 1} din ${hands.length}` : 'Locurile plicurilor'}</h1>
    {!open ? <><p>{hands.length > 1 ? 'Luați dispozitivul și întoarceți-vă cu spatele. Ceilalți nu se uită.' : 'Ceilalți așteaptă în altă cameră.'}</p><button className="main" onClick={() => setOpen(true)}>Arată-mi locurile</button></> :
      <><ul className="hide">{hands[who].map(e => { const l = all.find(x => x.id === places![e])!; return <li key={e}><Constellation name={e} size={64} /><div><b>{ep.envelopes[e].name}</b><span>{l.primary}</span><small>sau {l.alternative}</small></div></li>; })}</ul>
        <p className="note">Lăsați plicurile sigilate. Un copil trebuie să ajungă la ele fără să se urce pe nimic.</p>
        <button className="main" onClick={() => { if (last) onDone(places!); else { setWho(who + 1); setOpen(false); } }}>{last ? 'Totul e ascuns' : 'Gata, urmează altcineva'}</button></>}</section>;
}
