#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for part in freeze return joint; do sha256sum -c "$part.sha256"; done
for file in radiation scatter links storage joint audit; do python "$file.py" > "$file.log"; done
lean Response.lean >lean.log
z3 tests.smt2 >solver.log
test "$(grep -c "^'Response" lean.log)" = 13
test "$(grep -cx unsat solver.log)" = 8
test "$(grep -cx sat solver.log)" = 4
if grep -E 'sorryAx|error|warning:|unknown|timeout' lean.log solver.log; then exit 1; fi
python plot.py
cat radiation.log links.log joint.log audit.log
