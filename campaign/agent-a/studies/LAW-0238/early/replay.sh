#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 added.sha256 finite.sha256 box.sha256
for test in checks finite test; do python "$test.py" | diff -u "$test.log" -; done
echo 'Verified early radiation scalar obstruction, finite sign box and equal trace benchmark'
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean Early.lean | diff -u Early.log -
  echo 'Verified 5 Lean implications for early radiation'
fi
test "$(grep -c axioms Early.log)" -eq 5
if grep -E 'sorryAx|error:' Early.log; then exit 1; fi
