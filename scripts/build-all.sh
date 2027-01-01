#!/usr/bin/env bash
# Rebuilds everything from source: puzzles -> printables -> documents -> app -> checks.
set -euo pipefail; cd "$(dirname "$0")/.."
G=physical-product/generator
python3 $G/puzzles.py; python3 $G/build.py; python3 $G/solutions.py; python3 $G/forms.py; python3 $G/export_app.py
node scripts/render-pdf.cjs home_ & a=$!; node scripts/render-pdf.cjs prod_ & b=$!; node scripts/render-pdf.cjs - jobs-solutions.json & c=$!; node scripts/render-pdf.cjs - jobs-forms.json & d=$!
wait $a; wait $b; wait $c; wait $d
python3 scripts/cost_model.py > /dev/null
python3 -m pytest -q scripts/verify_physical.py
(cd frontend && npm test && npm run build && npm run build:offline)
