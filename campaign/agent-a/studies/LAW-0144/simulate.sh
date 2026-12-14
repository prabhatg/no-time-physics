#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
for f in freeze AgentB; do sha256sum -c "$f.sha256"; done
python3 -I k1_bicubic.py >k1_bicubic.log
diff -u k1_bicubic.out k1_bicubic.log
echo 'Agent B isolated replay identical'
for f in prior geometry transfer monads solver; do
    python "$f.py" >"$f.log"
    cat "$f.log"
done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 41
test "$(grep -cx sat standalone.log)" = 10
for f in Index Gauge; do lean "$f.lean" >"$f.log";done
test "$(cat Index.log Gauge.log | grep -c "^'")" = 36
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Index.log Gauge.log solver.log standalone.log;then exit 1;fi
cat Index.log Gauge.log
python chart.py
