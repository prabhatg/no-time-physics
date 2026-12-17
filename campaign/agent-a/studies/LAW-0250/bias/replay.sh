#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
if [[ "${1:-}" != --skip-lean ]]; then
  : "${MATHLIB_ROOT:?point MATHLIB_ROOT at built Mathlib 4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
  lean -j2 Nonlinear.lean | diff -u Nonlinear.log -
fi
test "$(grep -c 'axioms' Nonlinear.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Nonlinear.log; then exit 1; fi
python check.py | diff -u check.log -
echo 'Verified nonlinear charge and phase-sensitive baryon tests'
