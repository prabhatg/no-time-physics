#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 follow.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off motion.cpp -o "$d/motion"
"$d/motion" |diff -u motion.log - &
mp=$!
python current.py |diff -u current.log - &
cpid=$!
python bound.py |diff -u bound.log -
if [[ "${1:-}" != --skip-lean ]];then
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
 lean -j1 Mode.lean |diff -u Mode.log -
fi
wait "$mp"
wait "$cpid"
test "$(grep -c axioms Mode.log)" -eq 8
test "$(grep -c ' unsat$' bound.log)" -eq 5
test "$(grep -c ' sat$' bound.log)" -eq 3
if grep -E 'warning:|error:|sorryAx' Mode.log;then exit 1;fi
echo 'Turn current and mode checks passed'
