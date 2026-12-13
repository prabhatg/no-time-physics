#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in model readings split solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 41
test "$(grep -cx sat standalone.log)" = 8
for f in Port Bounds; do lean "$f.lean" >"$f.log"; done
test "$(cat Port.log Bounds.log | grep -c "^'")" = 30
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Port.log Bounds.log solver.log standalone.log; then exit 1; fi
python chart.py
cat model.log split.log readings.log solver.log Port.log Bounds.log
