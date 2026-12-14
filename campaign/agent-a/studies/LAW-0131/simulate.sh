#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in action lift guide score challenge solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 53
test "$(grep -cx sat standalone.log)" = 12
for f in Spectral Signals; do lean "$f.lean" >"$f.log"; done
test "$(cat Signals.log Spectral.log | grep -c "^'")" = 32
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Signals.log Spectral.log solver.log standalone.log; then exit 1; fi
python chart.py
cat action.log lift.log guide.log score.log challenge.log solver.log Signals.log Spectral.log
