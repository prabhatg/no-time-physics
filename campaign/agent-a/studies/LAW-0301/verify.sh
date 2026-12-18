#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 *-plan.sha256
python chart.py | diff -u action.svg -
for f in atomic channels checks pair slab sweep events modes gates; do
  python "$f.py" | diff -u "$f.log" -
  echo "$f passed"
done
test "$(grep -c ' unsat$' gates.log)" = 21
test "$(grep -c ' sat$' gates.log)" = 8
test "$(ls smt/*.smt2 | wc -l)" = 29
for s in smt/*.smt2; do
  r=$(z3 "$s")
  grep -Fxq "$(basename "$s" .smt2) $r" gates.log
done
test "$(grep -c '^theorem ' Slab.lean)" = 26
test "$(grep -c 'axioms' Slab.log)" = 26
if grep -E 'sorryAx|ofReduceBool|warning|error:' Slab.log; then exit 1; fi
if [[ ${1:-} != --skip-lean ]]; then
  bash proof.sh | diff -u Slab.log -
  echo 'Lean recompiled'
fi
here="$PWD"
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
g++ -std=c++17 -O3 -march=native -fPIC -shared intervals.cpp -o "$dir/order.so"
cd "$dir"
python "$here/diamonds.py" "$dir/order.so"
for m in 128 512 2048; do
  xz -dc "$here/raw$m.xz" | cmp - "raw$m.txt"
done
python "$here/bd.py" | diff -u "$here/bd.log" -
echo 'All 3072 interval histograms, mean and fluctuation tests passed'
echo '21 UNSAT 8 SAT 26 Lean declarations recorded'
