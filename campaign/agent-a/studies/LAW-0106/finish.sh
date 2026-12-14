#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
lean Source.lean >lean.log
test "$(grep -c "^'Source" lean.log)" = 17
if grep -E 'sorryAx|warning:|error:' lean.log; then exit 1; fi
z3 checks.smt2 >solver.log
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python score.py | tee score.log
python display.py
