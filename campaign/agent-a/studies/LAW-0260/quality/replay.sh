#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 light.sha256 extra.sha256
python test.py |diff -u test.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Quality.lean |diff -u Quality.log -
fi
test "$(grep -c axioms Quality.log)" -eq 15
if grep -E 'warning:|error:|sorryAx' Quality.log;then exit 1;fi
test "$(grep -c ' unsat$' test.log)" -eq 7
test "$(grep -c ' sat$' test.log)" -eq 5
echo 'Verified slope, quality and matching checks'
