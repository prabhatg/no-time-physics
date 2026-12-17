#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 follow.sha256
python portal.py |diff -u portal.log - &
pid=$!
python halo.py |diff -u halo.log -
python checks.py |diff -u checks.log -
if [[ ${1:-} != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Split.lean |diff -u Split.log -
fi
wait "$pid"
echo 'Verified cogenesis and halo checks'
