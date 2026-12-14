#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
sha256sum -c extension.sha256
for name in projector identity sectors predict score events solver; do
    python "$name.py" > "$name.log"
    cat "$name.log"
done
z3 queries.smt2 > standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 45
test "$(grep -cx sat standalone.log)" = 11
for name in Transfer Records Selection; do lean "$name.lean" > "$name.log"; done
test "$(cat Transfer.log Records.log Selection.log | grep -c "^'")" = 45
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Transfer.log Records.log Selection.log solver.log standalone.log; then exit 1; fi
cat Transfer.log Records.log Selection.log
python chart.py
