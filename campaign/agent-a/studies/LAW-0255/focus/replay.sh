#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
python bounds.py |diff -u bounds.log -
python check.py |diff -u check.log -
if [[ ${1:-} != --skip-lean ]]; then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Focus.lean |diff -u Focus.log -
fi
test "$(grep -c axioms Focus.log)" -eq 16
echo 'Focusing and compact control verified'
