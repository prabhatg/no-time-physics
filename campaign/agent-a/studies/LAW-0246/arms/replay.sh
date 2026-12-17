#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python grid.py | diff -u grid.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Grid.lean | diff -u Grid.log -
fi
test "$(grep -c 'axioms' Grid.log)" -eq 10
if grep -E 'sorryAx|error:|warning:' Grid.log; then exit 1; fi
test "$(grep -c ' unsat$' grid.log)" -eq 5
test "$(grep -c ' sat$' grid.log)" -eq 2
echo "Verified cross-arm separation, rational blind modes and marginal aliases"
