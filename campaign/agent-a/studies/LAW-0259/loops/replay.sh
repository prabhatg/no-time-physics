#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 thermal.sha256
python stress.py |diff -u stress.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Loop.lean |diff -u Loop.log -
fi
test "$(grep -c axioms Loop.log)" -eq 17
if grep -E 'warning:|error:|sorryAx' Loop.log;then exit 1;fi
test "$(grep -c ' unsat$' stress.log)" -eq 11
test "$(grep -c ' sat$' stress.log)" -eq 5
echo 'Verified relaxed radial, loop and sign checks'
