#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python active.py | diff -u results.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Active.lean | diff -u Active.log -
fi
test "$(grep -c 'axioms' Active.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Active.log; then exit 1; fi
test "$(grep -c ' unsat$' results.log)" -eq 3
test "$(grep -c ' sat$' results.log)" -eq 2
echo "Verified active clock, loss bound and ordering rivals"
