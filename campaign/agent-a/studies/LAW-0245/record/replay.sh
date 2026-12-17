#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256 energy.sha256
python record.py |diff -u record.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Gate.lean |diff -u Gate.log -
fi
test "$(grep -c 'axioms' Gate.log)" -eq 11
if grep -E 'sorryAx|error:|warning:' Gate.log;then exit 1;fi
echo "Verified recurrence, moment aliases and energy-matched rivals"
