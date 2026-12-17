#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256
python check.py |diff -u check.log -
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?supply built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Gate.lean |diff -u Gate.log -
fi
test "$(grep -c axioms Gate.log)" -eq 8
test "$(grep -c ' unsat$' check.log)" -eq 5
test "$(grep -c ' sat$' check.log)" -eq 2
if grep -E 'warning:|error:|sorryAx' Gate.log;then exit 1;fi
echo 'Verified neutral polarization and conditional transfer'
