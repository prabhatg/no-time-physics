#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in bounds rail precision instrument lifted solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 37
test "$(grep -cx sat standalone.log)" = 6
for f in Rail Majority; do lean "$f.lean" >"$f.log"; done
test "$(cat Rail.log Majority.log | grep -c "^'")" = 25
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Rail.log Majority.log solver.log standalone.log; then exit 1; fi
python figure.py
cat bounds.log rail.log precision.log instrument.log lifted.log solver.log Rail.log Majority.log
