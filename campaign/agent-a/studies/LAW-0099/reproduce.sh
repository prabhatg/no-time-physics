#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 extension.sha256 radiative.sha256 repair.sha256 visible.sha256
for f in vacuum selection breaking radiative repair visible quartic profiles reheating force; do
    python "$f.py" > "$f.log"
done
lean Balance.lean > lean.log
if grep -q sorryAx lean.log; then exit 1; fi
test "$(grep -c '^.Protection\.' lean.log)" = 16
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 10
test "$(grep -cx sat solver.log)" = 4
if grep -E 'unknown|error' solver.log; then exit 1; fi
python figure.py
