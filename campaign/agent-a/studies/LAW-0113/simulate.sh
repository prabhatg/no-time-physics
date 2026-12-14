#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for stage in freeze bus latency trade; do sha256sum -c "$stage.sha256"; done
python law.py >law.log
python gravitytest.py >gravitytest.log
python bus.py >bus.log
python latency.py >latency.log
python certify.py
python trade.py >trade.log
lean Exact.lean >exact.log &
exact=$!
lean Bound.lean >bound.log &
bound=$!
lean Constraint.lean >lean.log
z3 rows.smt2 >rows.log
z3 checks.smt2 >solver.log
z3 trade.smt2 >trade-solver.log
wait "$exact"
wait "$bound"
test "$(grep -c "^'" lean.log)" = 17
test "$(grep -c 'does not depend on any axioms' exact.log)" = 4
test "$(grep -c 'does not depend on any axioms' bound.log)" = 2
test "$(grep -cx unsat rows.log)" = 3
test "$(grep -cx unsat solver.log)" = 7
test "$(grep -cx sat solver.log)" = 4
test "$(grep -cx unsat trade-solver.log)" = 3
if grep -E 'error|warning:|sorryAx|unknown' lean.log exact.log bound.log solver.log rows.log trade-solver.log; then exit 1; fi
python audit.py >audit.log
python plot.py
cat audit.log trade.log
