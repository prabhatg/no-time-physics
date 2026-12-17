#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum --quiet -c plan.sha256 tail.sha256 contact.sha256
python pair.py | diff -u pair.log -
if [[ "${1:-}" != "--skip-lean" ]]; then
    : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
    lean -j2 Pair.lean | diff -u Pair.log -
fi
test "$(grep -c 'depends on axioms' Pair.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Pair.log; then exit 1; fi
echo 'Verified point-pair envelope, threshold calibration, matched contacts and Yukawa tail'
