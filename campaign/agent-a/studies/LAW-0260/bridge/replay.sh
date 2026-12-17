#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 seed.sha256 threshold.sha256
python cap.py |diff -u cap.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Bridge.lean |diff -u Bridge.log -
fi
test "$(grep -c axioms Bridge.log)" -eq 9
if grep -E 'warning:|error:|sorryAx' Bridge.log;then exit 1;fi
test "$(grep -c ' unsat$' cap.log)" -eq 5
test "$(grep -c ' sat$' cap.log)" -eq 2
python hot.py |diff -u hot.log -
echo 'Verified post-release transfer, opacity cap and carrier thresholds'
