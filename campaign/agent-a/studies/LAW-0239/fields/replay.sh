#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 spectro.sha256
python cones.py |diff -u cones.log -
python spectro.py |diff -u spectro.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
    : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
    lean -j2 Matter.lean |diff -u Matter.log -
fi
test "$(grep -c 'depends on axioms' Matter.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Matter.log; then exit 1; fi
echo 'Verified microscopic cones and spectroscopy scope'
