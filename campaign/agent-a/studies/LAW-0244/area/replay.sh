#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python checks.py |diff -u checks.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Section.lean |diff -u Section.log -
fi
test "$(grep -c 'axioms' Section.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Section.log;then exit 1;fi
echo 'Verified section area controls'
