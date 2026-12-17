#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 extra.sha256
if [[ "${1:-}" != --skip-lean ]];then
 : "${MATHLIB_ROOT:?need built Mathlib}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Trace.lean | diff -u Trace.log -
fi
test "$(grep -c axioms Trace.log)" -eq 8
if grep -E 'warning:|sorryAx|error:' Trace.log;then exit 1;fi
python check.py | diff -u check.log -
(cd ../eos;PYTHONPATH=. python ../pressure/pressure.py) |diff -u pressure.log -
echo "Verified pressure-inclusive rapid release and slow control"
