#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python costs.py | diff -u costs.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Budget.lean | diff -u Budget.log -
fi
test "$(grep -c 'axioms' Budget.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Budget.log; then exit 1; fi
test "$(grep -c ' unsat$' costs.log)" -eq 3
test "$(grep -c ' sat$' costs.log)" -eq 3
echo "Verified finite order, bounded spectrum and two-arm information estimates"
