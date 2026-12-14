#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
sha256sum -c prior.sha256
sha256sum -c pivot.sha256
python su.py >su.log & bench=$!
for n in gravity multiplet matter cross attacks ordered bridge ward roots solver; do
    python "$n.py" >"$n.log"
    cat "$n.log"
done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 58
test "$(grep -cx sat standalone.log)" = 12
for n in Gravity Crossed Vertex;do lean "$n.lean" >"$n.log";done
test "$(cat Gravity.log Vertex.log Crossed.log | grep -c "^'")" = 55
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Gravity.log Vertex.log Crossed.log solver.log standalone.log; then exit 1; fi
cat Gravity.log Vertex.log Crossed.log
python branches.py
python chart.py
wait "$bench"
cat su.log
