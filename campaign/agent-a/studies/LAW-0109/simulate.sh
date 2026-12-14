#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
sha256sum -c repair.sha256
sha256sum -c binding.sha256
lean Motion.lean >lean.log
test "$(grep -c "^'Motion" lean.log)" = 16
if grep -E 'sorryAx|error:|warning:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 8
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python ring.py >ring.log
python report.py
python recurrence.py >recurrence.log
python local.py >local.log
python binding.py >binding.log
python checks.py >checks.log
python plot.py
python audit.py >audit.log
cat checks.log audit.log
