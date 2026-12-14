#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in flux exact records circuit switch; do python "$name.py" >"$name.log"; done
python search.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 31
test "$(grep -cx sat standalone.log)" = 6
for f in Memory Selection; do lean "$f.lean" >"$f.log"; done
test "$(cat Memory.log Selection.log | grep -c "^'")" = 23
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Memory.log Selection.log solver.log standalone.log; then exit 1; fi
cat flux.log circuit.log records.log switch.log solver.log Memory.log Selection.log
