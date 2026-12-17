#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Barrier.lean |diff -u Barrier.log -
fi
test "$(grep -c axioms Barrier.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Barrier.log; then exit 1; fi
python check.py |diff -u check.log -
python production.py |diff -u production.log -
echo 'Verified the scalar barrier and reciprocal vacuum production'
