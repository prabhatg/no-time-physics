#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 follow.sha256
python fit.py |diff -u fit.log - &
p=$!
python checks.py |diff -u checks.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Single.lean |diff -u Single.log -
fi
test "$(grep -c axioms Single.log)" -eq 8
test "$(grep -c ' unsat$' checks.log)" -eq 6
test "$(grep -c ' sat$' checks.log)" -eq 3
if grep -E 'warning:|error:|sorryAx' Single.log;then exit 1;fi
wait "$p"
echo 'Single-angle checks passed'
