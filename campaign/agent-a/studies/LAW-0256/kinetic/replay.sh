#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python check.py |diff -u check.log -
python transport.py |diff -u transport.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Opacity.lean |diff -u Opacity.log -
fi
test "$(grep -c axioms Opacity.log)" -eq 16
if grep -E 'warning:|error:|sorryAx' Opacity.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 3
test "$(grep -c ' sat$' check.log)" -eq 4
echo 'Pair opacity and equilibration conditions verified'
