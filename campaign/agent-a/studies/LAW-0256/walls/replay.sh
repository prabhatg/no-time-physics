#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 LC_ALL=C PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
if [[ ${1:-} != --skip-lean ]];then
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j1 Wall.lean |diff -u Wall.log -
fi
test "$(grep -c axioms Wall.log)" -eq 15
if grep -E 'warning:|sorryAx|error:' Wall.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 5
test "$(grep -c ' sat$' check.log)" -eq 3
echo 'Wall calibration, energy and bias checks passed'
