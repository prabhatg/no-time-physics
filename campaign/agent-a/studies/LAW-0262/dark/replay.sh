#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256
python abundance.py |diff -u abundance.log - &
pid=$!
python detect.py |diff -u detect.log -
if [[ ${1:-} != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Odd.lean | diff -u Odd.log -
fi
wait "$pid"
echo 'Odd doublet checks passed'
