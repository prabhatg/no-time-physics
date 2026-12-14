#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
lean Transfer.lean > lean.log
test "$(grep -c "^'Transfer[.]" lean.log)" = 16
if grep -q 'sorryAx' lean.log; then exit 1;fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 5
if grep -Eq 'unknown|error' solver.log;then exit 1;fi
python scoring.py >scoring.log
python figure.py
