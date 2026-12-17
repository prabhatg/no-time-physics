#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
(g++ -std=c++17 -O3 -ffp-contract=off -Wall finite.cpp -o "$d/finite"; "$d/finite" |diff -q finite.log -) & p=$!
(python run.py |diff -q run.log -) & r=$!
if [[ "${1:-}" != --skip-lean ]];then
 : "${MATHLIB_ROOT:?need Mathlib 4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j2 Tower.lean |diff -u Tower.log -
fi
test "$(grep -c axioms Tower.log)" -eq 15
if grep -E 'warning:|error:|sorryAx' Tower.log;then exit 1;fi
test "$(grep -c ' unsat$' check.log)" -eq 6
test "$(grep -c ' sat$' check.log)" -eq 3
python check.py |diff -u check.log -
wait "$p";wait "$r"
echo 'Verified tower response, pressure and finite recurrence'
