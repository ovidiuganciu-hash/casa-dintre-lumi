import type { Episode } from '@engine';
const fx = import.meta.glob<string>('../../audio/effects/*.mp3', { eager: true, query: '?url', import: 'default' });
/** Drop audio/narration/<line id>.mp3 into the repository and rebuild: recordings replace the device voice. */
const voice = import.meta.glob<string>('../../audio/narration/*.mp3', { eager: true, query: '?url', import: 'default' });
const pick = (m: Record<string, string>, id: string) => Object.entries(m).find(([k]) => k.endsWith(`/${id}.mp3`))?.[1];
export const allAudio = () => [...Object.values(fx), ...Object.values(voice)];
export const settings = { muted: false, volume: 0.8 };
let el: HTMLAudioElement | null = null; let run = 0;
export function stop() { run++; if (el) { el.pause(); el = null; } if ('speechSynthesis' in window) speechSynthesis.cancel(); }
export function applyVolume() { if (el) { el.volume = settings.volume; el.muted = settings.muted; } if (settings.muted && 'speechSynthesis' in window) speechSynthesis.cancel(); }
function file(url: string): Promise<boolean> {
  return new Promise(res => {
    const a = new Audio(url); el = a; a.volume = settings.volume; a.muted = settings.muted;
    a.onended = () => res(true); a.onerror = () => res(false); a.onpause = () => { if (!a.ended) res(true); };
    a.play().catch(() => res(false));
  });
}
/** false means the sound could not be played; the caller shows the transcript. */
export async function playEffect(id: string): Promise<boolean> { stop(); const u = pick(fx, id); return u ? file(u) : false; }
export const hasRomanianVoice = () => 'speechSynthesis' in window && speechSynthesis.getVoices().some(v => v.lang.toLowerCase().startsWith('ro'));
function speak(text: string, rate: number, pitch: number): Promise<boolean> {
  return new Promise(res => {
    const v = 'speechSynthesis' in window && speechSynthesis.getVoices().find(x => x.lang.toLowerCase().startsWith('ro'));
    if (!v || settings.muted) return res(false);
    const u = new SpeechSynthesisUtterance(text); u.lang = 'ro-RO'; u.voice = v; u.rate = rate; u.pitch = pitch; u.volume = settings.volume;
    u.onend = () => res(true); u.onerror = () => res(false); speechSynthesis.speak(u);
  });
}
export async function playLine(ep: Episode, id: string, text: string): Promise<'ok' | 'read'> {
  stop(); const me = run; const line = ep.narrative.lines[id]; const v = ep.narrative.voices[line.voice];
  // long puzzle sounds have their own button; only short cues introduce a voice
  const cue = line.sound && !ep.missions.some(m => m.intro === id && m.sound?.id === line.sound) ? pick(fx, line.sound) : undefined;
  if (cue) await file(cue); if (me !== run) return 'ok';
  const rec = pick(voice, id); const ok = rec ? await file(rec) : await speak(text, v.rate, v.pitch);
  return ok || me !== run ? 'ok' : 'read';
}
document.addEventListener('visibilitychange', () => { if (document.hidden) stop(); });
