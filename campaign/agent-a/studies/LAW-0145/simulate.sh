#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -c 'import z3; assert z3.get_version_string()=="4.15.4"'
z3 --version | grep -q "version 4.15.4 "
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
for f in freeze AgentB prior; do sha256sum -c "$f.sha256"; done
python3 -I n1_tianyau.py >n1_tianyau.log
diff -u n1_tianyau.out n1_tianyau.log
echo 'Agent B isolated replay identical'
for f in wall projection primitive flat solver; do
    python "$f.py" >"$f.log"
    cat "$f.log"
done
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 36
test "$(grep -cx sat standalone.log)" = 13
for f in Wilson Running; do lean "$f.lean" >"$f.log";done
test "$(cat Wilson.log Running.log | grep -c "^'")" = 31
if grep -Ei 'unknown$|sorryAx|warning:|error:|timeout' Wilson.log Running.log solver.log standalone.log;then exit 1;fi
cat Wilson.log Running.log
python chart.py
