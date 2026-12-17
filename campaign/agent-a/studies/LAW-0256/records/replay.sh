#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extra.sha256
for file in bands packets check;do python "$file.py" | diff -u "$file.log" -;done
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Flight.lean |diff -u Flight.log -
fi
test "$(grep -c axioms Flight.log)" -eq 21
if grep -E 'warning:|sorryAx|error:' Flight.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 6
test "$(grep -c ' sat$' check.log)" -eq 4
echo 'Verified transfer errors and convex flight rivals'
