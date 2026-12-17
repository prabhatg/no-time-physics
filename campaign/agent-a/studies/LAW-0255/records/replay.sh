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
 lean -j2 Moment.lean |diff -u Moment.log -
fi
test "$(grep -c axioms Moment.log)" -eq 16
if grep -E 'warning:|sorryAx|error:' Moment.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 6
test "$(grep -c ' sat$' check.log)" -eq 4
echo 'Verified moment bounds and storage challenges'
