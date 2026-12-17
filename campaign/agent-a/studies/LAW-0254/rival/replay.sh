#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != --skip-lean ]];then
 : "${MATHLIB_ROOT:?need Mathlib 4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Rival.lean |diff -u Rival.log -
fi
test "$(grep -c axioms Rival.log)" -eq 12
if grep -E 'warning:|error:|sorryAx' Rival.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 5
test "$(grep -c ' sat$' check.log)" -eq 3
python check.py |diff -q check.log -
python scan.py |diff -q scan.log -
echo "Verified rival kinetic action, pulse and long-wave band"
