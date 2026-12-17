#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 pion.sha256
python test.py |diff -u test.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Pressure.lean |diff -u Pressure.log -
fi
test "$(grep -c axioms Pressure.log)" -eq 11
if grep -E 'warning:|error:|sorryAx' Pressure.log;then exit 1;fi
test "$(grep -c ' unsat$' test.log)" -eq 4
test "$(grep -c ' sat$' test.log)" -eq 3
echo 'Verified chiral pressure and angular multiplicity checks'
