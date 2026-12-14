#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for stage in freeze pointer capture band check mass; do sha256sum -c "$stage.sha256"; done
lean Carrier.lean >lean.log
test "$(grep -c "^'" lean.log)" = 15
if grep -E 'sorryAx|warning:|error:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 7
test "$(grep -cx sat solver.log)" = 3
if grep -E 'unknown|error' solver.log; then exit 1; fi
(python transfer.py >transfer.log && python ledger.py >ledger.log && python radial.py >radial.log && python mass.py) & base=$!
for job in check band capture pointer; do python "$job.py" >"$job.log"; done
wait "$base"
python audit.py >audit.log
python plot.py
cat audit.log ledger.log
