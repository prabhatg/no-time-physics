#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 material.sha256
python response.py | diff -u response.log -
python material.py | diff -u material.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Hidden.lean |diff -u Hidden.log -
fi
test "$(grep -c axioms Hidden.log)" -eq 10
if grep -E 'sorryAx|error:|warning:' Hidden.log;then exit 1;fi
echo 'Verified hidden electronic strain rivals'
