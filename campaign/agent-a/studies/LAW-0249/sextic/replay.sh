#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?supply built Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Sextic.lean | diff -u Sextic.log -
fi
test "$(grep -c axioms Sextic.log)" -eq 9
if grep -E 'sorryAx|error:|warning:' Sextic.log; then exit 1; fi
python checks.py |diff -u checks.log -
test "$(grep -c ' unsat$' checks.log)" -eq 5
test "$(grep -c ' sat$' checks.log)" -eq 2
python dynamics.py |diff -u dynamics.log -
echo "Verified sextic energy barrier, trajectory tests, and final Yukawa pole."
