#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 exchange.sha256
python lab.py |diff -u lab.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Bulk.lean |diff -u Bulk.log -
fi
test "$(grep -c axioms Bulk.log)" -eq 19
if grep -E 'warning:|error:|sorryAx' Bulk.log;then exit 1;fi
test "$(grep -c ' unsat$' lab.log)" -eq 8
test "$(grep -c ' sat$' lab.log)" -eq 5
echo 'Verified cold sign controls and mixed-pole response'
