#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 counts.sha256
python tail.py |diff -u tail.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Shell.lean |diff -u Shell.log -
fi
test "$(grep -c axioms Shell.log)" -eq 9
if grep -E 'warning:|error:|sorryAx' Shell.log;then exit 1;fi
test "$(grep -c ' unsat$' tail.log)" -eq 3
test "$(grep -c ' sat$' tail.log)" -eq 4
python bins.py |diff -u bins.log -
echo 'Verified resolved inverse decays, matched spectra and tail tests'
