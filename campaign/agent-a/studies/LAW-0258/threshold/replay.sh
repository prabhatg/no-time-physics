#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python charges.py |diff -u charges.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Match.lean |diff -u Match.log -
fi
test "$(grep -c axioms Match.log)" -eq 17
test "$(grep -c ' unsat$' charges.log)" -eq 7
test "$(grep -c ' sat$' charges.log)" -eq 5
if grep -E 'warning:|error:|sorryAx' Match.log;then exit 1;fi
echo 'Threshold transfer and isotope rank verified'
