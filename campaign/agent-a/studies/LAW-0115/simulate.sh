#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in freeze challenge aperture; do sha256sum -c "$s.sha256"; done
for script in source feedback challenge aperture moments audit; do python "$script.py" > "$script.log"; done
lean Balance.lean >lean.log
lean Finite.lean >finite.log
z3 check.smt2 >solver.log
test "$(grep -c "^'Balance" lean.log)" = 13
test "$(grep -c "^'FiniteRods" finite.log)" = 2
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 4
if grep -E 'sorryAx|error:|[(]error|warning:|^unknown|timeout' lean.log finite.log solver.log; then exit 1;fi
python plot.py
cat audit.log moments.log aperture.log
