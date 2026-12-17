#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extension.sha256
: "${MATHLIB_ROOT:?supply Mathlib 4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
lean Cones.lean | diff -u Cones.log -
test "$(grep -c 'depends on axioms' Cones.log)" -eq 4
if grep -E 'sorryAx|error:' Cones.log; then exit 1; fi
python cone.py | diff -u cone.log -
echo 'Verified crossing vacuum flux, kinetic bath and finite-count contrast'
