#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 adversary.sha256 review520.sha256
python scatter.py | diff -u scatter.log -
if [[ "${1:-}" != '--skip-lean' ]]; then
  : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j2 Shape.lean | diff -u Shape.log -
fi
test "$(grep -c 'depends on axioms' Shape.log)" -eq 5
if grep -E 'sorryAx|error:|warning:' Shape.log; then exit 1; fi
echo 'Verified two-energy neutron transmission and separable rivals'
