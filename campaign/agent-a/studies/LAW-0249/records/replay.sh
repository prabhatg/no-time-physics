#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256
python clock.py |diff -u results.log -
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?set MATHLIB_ROOT to built Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Winding.lean |diff -u Winding.log -
fi
test "$(grep -c axioms Winding.log)" -eq 7
if grep -E 'warning:|sorryAx|error:' Winding.log;then exit 1;fi
test "$(grep -c ' unsat$' results.log)" -eq 3
test "$(grep -c ' sat$' results.log)" -eq 4
echo 'Verified winding clock, exchange aliases and hidden heat'
