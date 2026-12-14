#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
for name in field exact audit transfer solver; do python "$name.py" >"$name.log"; done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 43
test "$(grep -cx sat standalone.log)" = 9
for f in Gauss Work; do lean "$f.lean" >"$f.log"; done
test "$(cat Gauss.log Work.log | grep -c "^'")" = 26
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Gauss.log Work.log solver.log standalone.log; then exit 1; fi
python chart.py
cat field.log audit.log transfer.log solver.log Gauss.log Work.log
cut -c1-112 exact.log
