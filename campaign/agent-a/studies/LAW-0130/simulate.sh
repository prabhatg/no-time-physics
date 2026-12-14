#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in centroid collision audit meter solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 50
test "$(grep -cx sat standalone.log)" = 13
for f in Inertia Order; do lean "$f.lean" >"$f.log"; done
test "$(cat Order.log Inertia.log | grep -c "^'")" = 29
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Order.log Inertia.log solver.log standalone.log; then exit 1; fi
python chart.py
cat centroid.log collision.log audit.log meter.log solver.log Order.log Inertia.log
