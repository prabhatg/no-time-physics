#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in law loop bridge instrument solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 47
test "$(grep -cx sat standalone.log)" = 7
for f in Flux Cone; do lean "$f.lean" >"$f.log"; done
test "$(cat Cone.log Flux.log | grep -c "^'")" = 27
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Cone.log Flux.log solver.log standalone.log; then exit 1; fi
python chart.py
cat law.log loop.log bridge.log instrument.log solver.log Cone.log Flux.log
