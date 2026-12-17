#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 mix.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off carrier.cpp -o "$d/carrier"
"$d/carrier" |diff -q carrier.log - &
p=$!
python analyze.py|diff -u analyze.log -
python bound.py|diff -u bound.log -
python fall.py|diff -u fall.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Burst.lean |diff -u Burst.log -
fi
test "$(grep -c axioms Burst.log)" -eq 9
test "$(grep -c ' unsat$' bound.log)" -eq 6
test "$(grep -c ' sat$' bound.log)" -eq 3
if grep -E 'warning:|error:|sorryAx' Burst.log;then exit 1;fi
wait "$p"
echo 'Carrier checks passed'
