#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python sweep.py |diff -u sweep.log -
python certify.py |diff -u certify.log -
python check.py |diff -u check.log -
if [[ ${1:-} != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Pulse.lean |diff -u Pulse.log -
fi
test "$(grep -c axioms Pulse.log)" -eq 10
echo 'First-pulse transfer verified'
