#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256 free.sha256
python arm.py |diff -u arm.log -
python free.py |diff -u free.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Arm.lean |diff -u Arm.log -
  lean -j2 Free.lean |diff -u Free.log -
fi
test "$(grep -c 'axioms' Arm.log)" -eq 8
test "$(grep -c 'axioms' Free.log)" -eq 4
if grep -E 'sorryAx|error:|warning:' Arm.log Free.log; then exit 1; fi
echo 'Verified atomistic timing and radar rivals'
