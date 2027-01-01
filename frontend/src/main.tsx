import { Component, StrictMode, type ReactNode } from 'react'; import { createRoot } from 'react-dom/client';
import { validateEpisode } from '@engine'; import { App } from './App'; import { shelf } from './episode'; import { allAudio } from './audio'; import './fonts.css'; import './style.css';
class Guard extends Component<{ children: ReactNode }, { bad: boolean }> {
  state = { bad: false }; static getDerivedStateFromError() { return { bad: true }; }
  render() { return this.state.bad ? <main className="sheet"><h1>O scândură s-a mișcat</h1><p>Ceva nu a mers. Progresul este salvat. Reîncărcați pagina și continuați.</p><button className="main" onClick={() => location.reload()}>Reîncarcă</button></main> : this.props.children; }
}
const problems = shelf.flatMap(x => (x.episode ? validateEpisode(x.episode) : []));
if (problems.length) console.error('Episode configuration', problems);
createRoot(document.getElementById('root')!).render(<StrictMode><Guard>{problems.length ? <main className="sheet"><h1>Episodul nu poate fi deschis</h1><p>Fișierele lui sunt incomplete. Descărcați din nou aplicația.</p></main> : <App />}</Guard></StrictMode>);
if (import.meta.env.PROD && import.meta.env.MODE !== 'standalone' && 'serviceWorker' in navigator && location.protocol !== 'file:')
  navigator.serviceWorker.register('./sw.js').then(async () => { const r = await navigator.serviceWorker.ready; r.active?.postMessage({ precache: [...allAudio(), ...performance.getEntriesByType('resource').map(e => e.name)].filter(u => !u.startsWith('data:') && new URL(u, location.href).origin === location.origin && !u.endsWith('sw.js')) }); }).catch(() => { /* the game still works online */ });
