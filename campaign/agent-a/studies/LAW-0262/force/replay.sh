#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 photon.sha256
for task in windows profile mix photon; do python "$task.py" |diff -u "$task.log" - ; done
if [[ ${1:-} != --skip-lean ]]; then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Shape.lean |diff -u Shape.log -
fi
echo 'Force-class and spectral-shape checks passed'
