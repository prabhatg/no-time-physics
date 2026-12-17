#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python check.py | diff -u check.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply built Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Gate.lean |diff -u Gate.log -
fi
test "$(grep -c axioms Gate.log)" -eq 9
if grep -E 'sorryAx|error:|warning:' Gate.log;then exit 1;fi
echo 'Verified trigger bounds, curvature sign, and vacuum decay thresholds'
