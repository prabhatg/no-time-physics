#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python scan.py | diff -u scan.log -
python bound.py | diff -u bound.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Frame.lean |diff -u Frame.log -
fi
test "$(grep -c axioms Frame.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Frame.log;then exit 1;fi
echo 'Verified mixed spectral contrasts and sharp two-field bounds'
