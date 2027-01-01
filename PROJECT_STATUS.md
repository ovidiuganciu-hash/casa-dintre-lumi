# Project status

Version 3.0.0. Everything that can be built and checked on a computer is done. Nothing has been printed, folded, cut or played by a family yet.

## Milestones

| # | Milestone | State |
|---|---|---|
| 1 | Discovery and review of Pilot 2.0 | Done |
| 2 | Story, characters, tone | Done |
| 3 | Mission graph and artifacts | Done |
| 4 | Nine puzzles, hints, proofs | Done |
| 5 | Illustrations, components, packaging, PDFs | Done |
| 6 | Engine, app, sound effects, offline version | Done |
| 7 | Quality assurance | Done on computer. Physical part open |
| 8 | Costs, playtest kit, release archives | Done |

## Results of the last run

| Check | Result |
|---|---|
| Mechanical puzzle proofs (`scripts/verify_physical.py`) | 15 passed |
| Engine and content tests (Vitest) | 28 passed |
| Browser tests, phone, tablet and desktop sizes (Playwright, Chromium) | 27 passed |
| Text clipping and embedded fonts in all PDFs | 0 problems |
| Blind solve by an independent AI agent from page images | All 9 missions and the optional one solved. The problems it found were fixed, but the corrected sheets were **not** blind-tested again |

## Not executed

- Printing, cutting, folding, sealing, and mission 8 on real paper at a real lamp
- Any play session with people. Times (75 to 100 minutes) and difficulty are design estimates
- Real iPhones and Android phones, Safari, Firefox, screen readers
- The Romanian voice of real devices. There are no recorded narrations
- CMYK conversion, PDF/X, colour proof, supplier review of the die lines
- Supplier quotes, and legal and safety review

## Next steps, in order

1. Someone outside the family prints and assembles one set.
2. Test mission 8 (three letters on 80 g/m² paper) and mission 7 (folding) on that set.
3. Play once with one family and observe silently. Fix what blocks.
4. Run the five-family round in [docs/playtesting.md](docs/playtesting.md).
5. Ask for printer quotes, replace the blue cells in the cost workbook, then decide price and volume.
6. Start the professional reviews in [docs/launch-checklist.md](docs/launch-checklist.md).

The working backlog is in [docs/backlog.md](docs/backlog.md).
