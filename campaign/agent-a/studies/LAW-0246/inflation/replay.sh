#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python certify.py |diff -u certify.log -
python evolve.py |diff -u evolve.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Inflation.lean |diff -u Inflation.log -
fi
test "$(grep -c axioms Inflation.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Inflation.log;then exit 1;fi
echo 'Verified Jordan vacuum envelopes, radiation exit and acceleration'
