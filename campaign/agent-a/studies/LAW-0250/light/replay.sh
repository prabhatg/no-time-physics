#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python light.py | diff -u light.log -
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?set MATHLIB_ROOT to built Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Light.lean |diff -u Light.log -
fi
test "$(grep -c axioms Light.log)" -eq 8
if grep -E 'warning:|sorryAx|error:' Light.log;then exit 1;fi
test "$(grep -c ' unsat$' light.log)" -eq 5
test "$(grep -c ' sat$' light.log)" -eq 2
echo 'Verified timing, gate stability and curvaton tests'
