#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 transfer.sha256 boundary.sha256 ensemble.sha256 escape.sha256
for f in geometry stress production audit thresholds flux sensitivity ensemble escape; do
    python "$f.py" > "$f.log"
done
lean Ward.lean > lean.log
if grep -q sorryAx lean.log; then exit 1; fi
test "$(grep -c '^.Ward\.' lean.log)" = 18
z3 checks.smt2 > solver.log
test "$(grep -cx unsat solver.log)" = 12
test "$(grep -cx sat solver.log)" = 2
if grep -E 'unknown|error' solver.log; then exit 1; fi
python figure.py
