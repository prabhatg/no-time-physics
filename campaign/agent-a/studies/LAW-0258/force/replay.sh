#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 instrument.sha256
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Rank.lean |diff -u Rank.log -
fi
test "$(grep -c axioms Rank.log)" -eq 12
if grep -E 'warning:|error:|sorryAx' Rank.log;then exit 1;fi
python force.py |diff -u force.log -
echo 'Five point force check passed'
