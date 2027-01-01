/** Content schema for an episode. See docs/content-schema.md. */
export interface Option { id: string; label: string; glyph?: string }
export type AnswerSpec =
  | { type: 'text'; accept: string[] }
  | { type: 'code'; value: string }
  | { type: 'texts'; fields: { label: string; accept: string[] }[] }
  | { type: 'choice'; value: string; options: Option[] }
  | { type: 'choices'; slots: string[]; value: string[]; options: Option[] }
  | { type: 'sequence'; value: string[]; options: Option[] }
  | { type: 'directions'; value: Direction[] };
export type Direction = 'sus' | 'jos' | 'stanga' | 'dreapta';
export interface Feedback { default: string; near?: Record<string, string> }
export interface Stage { id: string; prompt: string; answer: AnswerSpec; feedback: Feedback; hints: [string, string, string]; midline?: string }
export interface SoundSpec { id: string; label: string; transcript: string; pattern?: number[] }
export interface Mission {
  id: string; act: number; title: string; envelope: string; requires: string[];
  intro: string; outro: string; grants: string[]; sound?: SoundSpec; stages: Stage[];
}
export interface Envelope { name: string; seal: string }
export interface Artifact { name: string; glyph: string; note: string }
export interface TimerMode { id: string; label: string; minutes: number | null; note: string }
export interface Ending { id: string; title: string; requires: string[]; flag?: { name: string; value: string } }
export interface OptionalDiscovery {
  id: string; after: string; title: string; prompt: string; answer: AnswerSpec; feedback: Feedback;
  hints: [string, string, string]; input: { label: string; maxLength: number };
}
export interface Location { id: string; label: string; primary: string; alternative: string; riddle: string; hint: string }
export interface LocationConfig { safety: string; locations: Location[]; defaults: Record<string, string> }
export interface Line { voice: string; text: string; sound?: string }
export interface StoryChoice { after: string; flag: string; prompt: string; options: { id: string; label: string; reply: string }[] }
export interface EndingText { option: string; promise: string; line: string; ritual: string; echo: Record<string, string> }
export interface Narrative {
  voices: Record<string, { name: string; rate: number; pitch: number }>;
  lines: Record<string, Line>; choice: StoryChoice; endings: Record<string, EndingText>;
}
export interface Episode {
  schemaVersion: number; id: string; series: string; title: string; version: string; language: string;
  timers: TimerMode[]; acts: { id: number; title: string }[]; envelopes: Record<string, Envelope>;
  artifacts: Record<string, Artifact>; startArtifacts: string[]; missions: Mission[];
  optional: OptionalDiscovery; endings: Ending[]; locations: LocationConfig; narrative: Narrative;
}
/** What the interface submits; shape follows the answer type. */
export type Submission = string | string[];
export interface Session {
  v: 3; episode: string; startedAt: number; timerMode: string; elapsed: number; since: number | null;
  team: string; players: string[]; places: Record<string, string>;
  found: string[]; stage: Record<string, number>; solved: string[];
  hints: Record<string, number>; placeHints: Record<string, number>; attempts: Record<string, number>;
  solvedAt: Record<string, number>; artifacts: string[]; flags: Record<string, string>;
  echoName: string | null; optionalDone: boolean; ending: string | null; timeUpSeen: boolean;
  /** narrative lines waiting to be read, oldest first */
  queue: { line: string; grants: string[] }[];
}
