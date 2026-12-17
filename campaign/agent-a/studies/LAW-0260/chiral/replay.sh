#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 model.sha256 mirror.sha256
python test.py |diff -u test.log -
python mirror.py |diff -u mirror.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Match.lean |diff -u Match.log -
fi
test "$(grep -c axioms Match.log)" -eq 19
if grep -E 'warning:|error:|sorryAx' Match.log;then exit 1;fi
test "$(cat test.log mirror.log |grep -c ' unsat$')" -eq 10
test "$(cat test.log mirror.log |grep -c ' sat$')" -eq 6
echo 'Verified chiral vacuum and gapped gas checks'
