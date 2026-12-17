#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 monitor.sha256
python check.py |diff -u check.log -
if [[ "${1:-}" != --skip-lean ]]; then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Coincidence.lean |diff -u Coincidence.log -
fi
test "$(grep -c 'depends on axioms' Coincidence.log)" -eq 16
test "$(grep -c ' unsat$' check.log)" -eq 9
test "$(grep -c ' sat$' check.log)" -eq 5
if grep -E 'error:|warning:|sorryAx' Coincidence.log;then exit 1;fi
echo 'Verified triple records, compensated flight and sensor budgets'
