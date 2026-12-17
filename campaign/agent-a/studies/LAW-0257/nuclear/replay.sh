#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python slab.py |diff -u slab.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Ward.lean |diff -u Ward.log -
fi
test "$(grep -c axioms Ward.log)" -eq 11
if grep -E 'warning:|error:|sorryAx' Ward.log;then exit 1;fi
echo 'Composite charge and slab checks passed'
