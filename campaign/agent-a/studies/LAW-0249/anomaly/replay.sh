#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?point MATHLIB_ROOT at built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Anomaly.lean | diff -u Anomaly.log -
fi
test "$(grep -c 'axioms' Anomaly.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Anomaly.log; then exit 1; fi
test "$(grep -c ' unsat$' check.log)" -eq 9
test "$(grep -c ' sat$' check.log)" -eq 2
echo 'Verified electroweak response and network bound'
