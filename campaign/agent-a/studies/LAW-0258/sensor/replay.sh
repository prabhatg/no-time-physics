#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Sensor.lean |diff -u Sensor.log -
fi
test "$(grep -c axioms Sensor.log)" -eq 8
if grep -E 'warning:|error:|sorryAx' Sensor.log;then exit 1;fi
python sensor.py |diff -u sensor.log -
echo 'Coated Ca readout check passed'
