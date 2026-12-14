#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in freeze controls echo; do sha256sum -c "$s.sha256"; done
for s in kernel motion quantum correction echoes; do python "$s.py" >"$s.log"; done
python instruments.py
python bounds.py
lean Response.lean >lean.log
lean Echo.lean >echo-lean.log
z3 echo.smt2 >echo-solver.log
test "$(grep -c "^.Echo" echo-lean.log)" = 4
test "$(grep -cx unsat echo-solver.log)" = 2
z3 check.smt2 >solver.log
test "$(grep -c "^'Response" lean.log)" = 9
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 4
if grep -E 'sorryAx|error:|[(]error|warning:|^unknown|timeout' lean.log solver.log echo-lean.log echo-solver.log; then exit 1;fi
python audit.py >audit.log
python plot.py
python echo_plot.py
cat audit.log
