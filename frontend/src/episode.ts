import meta from '../../episodes/episode-01/episode.json';
import locations from '../../episodes/episode-01/locations/locations.json';
import narrative from '../../episodes/episode-01/narrative/narrative.json';
import type { Episode, Mission } from '@engine';
const files = import.meta.glob<Mission>('../../episodes/episode-01/missions/*.json', { eager: true, import: 'default' });
const byId = new Map(Object.values(files).map(m => [m.id, m]));
export const episode01 = { ...meta, missions: meta.missions.map(id => byId.get(id)!), locations, narrative } as unknown as Episode;
/** Episode shelf: add an entry here to publish another episode in the same app. */
export const shelf: { episode: Episode | null; number: number; title: string; note: string }[] = [
  { episode: episode01, number: 1, title: episode01.title, note: 'Nouă plicuri, o fereastră, o voce care se întoarce.' },
  { episode: null, number: 2, title: 'Sub scară', note: 'Cineva a aprins o lumină acolo. În pregătire.' },
];
