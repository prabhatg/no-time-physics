#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256
if [[ "${1:-}" != --skip-lean ]]; then
 : "${MATHLIB_ROOT:?need Mathlib 4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Pivot.lean |diff -u Pivot.log -
fi
test "$(grep -c axioms Pivot.log)" -eq 10
if grep -E 'warning:|error:|sorryAx' Pivot.log;then exit 1;fi
python check.py |diff -u check.log -
test "$(grep -c ' unsat$' check.log)" -eq 4
test "$(grep -c ' sat$' check.log)" -eq 3
python average.py |diff -q average.log -
python model.py |diff -q model.log -
echo "Verified tilted release, geometric delay and finite-band transfer bounds"
