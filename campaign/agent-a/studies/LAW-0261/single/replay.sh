#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 rival.sha256 zero.sha256 bose.sha256
python roll.py |diff -u roll.log - &
pid=$!
python check.py |diff -u check.log -
python release.py |diff -u release.log -
if [[ ${1:-} != --skip-lean ]];then
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
    lean -j1 Single.lean |diff -u Single.log -
fi
test "$(grep -c axioms Single.log)" -eq 22
if grep -E 'warning:|error:|sorryAx' Single.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 6
test "$(grep -c ' sat$' check.log)" -eq 4
wait "$pid"
echo 'Verified single-sector pivot and false force signature'
