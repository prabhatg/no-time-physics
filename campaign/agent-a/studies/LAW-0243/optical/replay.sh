#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 bi-plan.sha256
python checks.py |diff -u checks.log -
python bi.py | diff -u bi.log -
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Polar.lean|diff -u Polar.log -
fi
test "$(grep -c 'depends on axioms' Polar.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Polar.log;then exit 1;fi
echo 'Verified ZnO optical strength, Maxwell boundary and precision controls'
