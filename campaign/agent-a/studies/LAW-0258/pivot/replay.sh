#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python modes.py |diff -u modes.log -
python offset.py |diff -u offset.log -
python check.py |diff -u check.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Axis.lean |diff -u Axis.log -
fi
test "$(grep -c axioms Axis.log)" -eq 12
test "$(grep -c ' unsat$' check.log)" -eq 5
test "$(grep -c ' sat$' check.log)" -eq 3
if grep -E 'warning:|error:|sorryAx' Axis.log;then exit 1;fi
echo 'Cartesian pivot checked'
