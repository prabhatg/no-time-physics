#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 flux.sha256 cap.sha256
python locks.py |diff -u locks.log -
if [[ ${1:-} != --skip-lean ]];then
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
    lean -j2 Scale.lean |diff -u Scale.log -
fi
test "$(grep -c axioms Scale.log)" -eq 21
if grep -E 'warning:|error:|sorryAx' Scale.log;then exit 1;fi
echo "Scale adjustment tests passed"
