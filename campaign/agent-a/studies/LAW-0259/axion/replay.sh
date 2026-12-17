#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extra.sha256 transfer.sha256
python emission.py |diff -u emission.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Axion.lean |diff -u Axion.log -
fi
test "$(grep -c axioms Axion.log)" -eq 14
test "$(grep -c ' unsat$' emission.log)" -eq 5
test "$(grep -c ' sat$' emission.log)" -eq 5
echo 'Axion matching and freeze-in checks passed'
