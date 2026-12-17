#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
if [[ "${1:-}" != --skip-lean ]];then
 : "${MATHLIB_ROOT:?point to built Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Portal.lean | diff -u Portal.log -
fi
test "$(grep -c axioms Portal.log)" -eq 12
if grep -E 'warning:|error:|sorryAx' Portal.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 6
test "$(grep -c ' sat$' check.log)" -eq 3
echo 'Verified Schwinger first-hit and visible heat bounds, dark radiation inventory.'
