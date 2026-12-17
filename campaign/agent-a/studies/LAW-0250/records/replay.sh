#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256
python test.py | diff -u results.log -
python sample.py |diff -u sample.log -
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?set MATHLIB_ROOT to built Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Pair.lean |diff -u Pair.log -
fi
test "$(grep -c axioms Pair.log)" -eq 11
if grep -E 'warning:|sorryAx|error:' Pair.log;then exit 1;fi
test "$(grep -c ' unsat$' results.log)" -eq 3
test "$(grep -c ' sat$' results.log)" -eq 5
echo 'Verified reciprocal pair phases, aliases and collision-robust separability test'
