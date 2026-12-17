#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 followup.sha256 count-plan.sha256
: "${MATHLIB_ROOT:?supply Mathlib 4.19.0}"
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
lean Evolve.lean | diff -u Evolve.log -
test "$(grep -c 'depends on axioms' Evolve.log)" -eq 6
if grep -E 'sorryAx|error:' Evolve.log; then exit 1; fi
python evolve.py | diff -u evolve.log -
echo 'Verified covariant composition, separated transport, aperture, timing and chord tests'
