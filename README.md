# Casa dintre lumi · Episodul 1: Fereastra dispărută (V3.0)

A boxed escape room for one family team of three (one child aged 8 to 10, two adults). Nine sealed envelopes are hidden around the family's own home. A Romanian companion app tells the story, checks answers and gives hints. The app needs no account and works offline after the first visit.

**Status:** complete as a prototype. Not yet printed, and not yet played by a real family. See [PROJECT_STATUS.md](PROJECT_STATUS.md).

## Try it

1. Ask someone who will **not** play to print `release/print-at-home/Casa_dintre_lumi_TOT_SETUL_A4.pdf` (30 sheets, 100% scale) and follow `release/print-at-home/CITESTE_INTAI_Montaj.pdf`.
2. Open `release/offline-app/Casa_dintre_lumi.html` in a browser on a laptop. Phones and tablets need the hosted version, because their file viewers often block saved progress and sound. See [docs/deployment.md](docs/deployment.md).
3. Play. Do not open `solutions/` or anything marked SPOILERE.

## Folders

| Folder | What is inside | Spoilers |
|---|---|---|
| `release/print-at-home`, `release/offline-app` | What a test family needs | No written solutions, but the sheets show the puzzles |
| `release/production-kit` | Print files with bleed, BOM, assembly and quality control | Yes |
| `release/solutions-SPOILERS`, `solutions/`, `docs/` | Walkthrough, specifications, design documents | Yes |
| `release/playtest`, `release/business` | Test forms, cost workbook | Partly |
| `episodes/episode-01` | All content as JSON: missions, hints, story, places | Yes |
| `game-engine`, `frontend` | Engine and app (TypeScript, React, Vite) | Yes |
| `physical-product/generator` | Python that draws every component and builds the PDFs | Yes |
| `audio`, `design` | Sound effects, voice script, fonts, logo, colours | Script has spoilers |

## Build

Needs Node 22 or newer, Python 3.11 or newer with `openpyxl numpy pytest`, LibreOffice and Chromium through Playwright.

```bash
(cd frontend && npm install)
bash scripts/build-all.sh                    # puzzles, PDFs, documents, app, unit checks
(cd frontend && npx playwright test)         # browser tests in 3 screen sizes
python3 scripts/package_release.py           # release/archives/*.zip (after a commit)
```

Change a puzzle in one place only, `physical-product/generator/puzzles.py` or `episodes/episode-01`, then rebuild. The printables, solutions, specifications and tests all read from there.
