#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in graph forecast audit solver exact; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 42
test "$(grep -cx sat standalone.log)" = 6
for f in Receipt Spectrum; do lean "$f.lean" >"$f.log"; done
test "$(cat Receipt.log Spectrum.log | grep -c "^'")" = 25
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Receipt.log Spectrum.log solver.log standalone.log; then exit 1; fi
python figure.py
cat graph.log forecast.log audit.log solver.log Receipt.log Spectrum.log
cut -c1-56 exact.log
