#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256
python sample.py | diff -u counts.log -
python check.py | diff -u check.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?set MATHLIB_ROOT to built Mathlib 4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Route.lean |diff -u Route.log -
fi
test "$(grep -c axioms Route.log)" -eq 9
if grep -E 'warning:|sorryAx|error:' Route.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 4
test "$(grep -c ' sat$' check.log)" -eq 3
echo 'Verified six-state keyed shutter, ratio and message-limited bypass'
