#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in returns spectrum quantum transfer solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 58
test "$(grep -cx sat standalone.log)" = 8
for f in Balance Phase; do lean "$f.lean" >"$f.log"; done
test "$(cat Phase.log Balance.log | grep -c "^'")" = 33
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Phase.log Balance.log solver.log standalone.log; then exit 1; fi
python chart.py
cat returns.log spectrum.log quantum.log transfer.log solver.log Phase.log Balance.log
