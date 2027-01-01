# Architecture

```
puzzles.py (seeded) ──> puzzles.json ──> components.py ──> home PDFs, production PDFs, solutions
                            │
episodes/episode-01 JSON ───┼──> game-engine (pure TypeScript) ──> frontend (React) ──> hosted PWA
                            │                                                       └──> one HTML file
                            └──> verify_physical.py, Vitest, Playwright
```

- **Content is data.** Missions, answers, hints, feedback, story, places and endings are JSON. The engine has no mission-specific code.
- **The engine is pure.** Session in, session out. The app stores it in `localStorage`. The timer uses wall-clock time, and it pauses itself after ten minutes away.
- **Answers** ignore case, spaces, hyphens and Romanian diacritics. Codes keep leading zeros.
- **The app checks the episode when it starts** and shows a Romanian message instead of a broken game.
- **Offline:** a service worker for the hosted version, inlined assets for the single file.
- **Sound:** generated effects. Speech uses `audio/narration/<line id>.mp3` if it exists, otherwise a Romanian device voice, otherwise text alone.

## No security claim

Answers are inside the app and a curious person can read them. That is acceptable for a board game. It would not be for activation codes. See `backend/README.md`.

## Content schema

Types are in `game-engine/src/types.ts`. A new episode is a folder with the same files: `episode.json` (timers, acts, envelopes, artifacts, mission order), `missions/*.json` (requires, grants, stages with answer, feedback and three hints), `narrative/narrative.json` (voices, lines, choice, endings), `locations/locations.json`. Import it in `frontend/src/episode.ts`. Answer types are text, choice, order and several fields.
