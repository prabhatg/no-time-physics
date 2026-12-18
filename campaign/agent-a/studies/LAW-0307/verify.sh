#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256 forecast.sha256 extension.sha256 obstruction.sha256 census.sha256 review-plan.sha256 support.sha256 escape.sha256 triples.sha256
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
for mod in Memory Closing; do
  if [[ ${1:-} != --skip-lean ]]; then
    bash proof.sh "$mod"|diff -u "$mod.log" -
    echo "$mod recompiled"
  fi
  if grep -E 'warning|sorryAx|error:' "$mod.log"; then exit 1; fi
done
test "$(cat Memory.log Closing.log |grep -c 'axioms')" = 47
for target in hunt census;do
    g++ -O3 -std=c++17 "$target.cpp" -o "$temp/$target"
    "$temp/$target"|diff -u "$target.log" -
    echo "$target passed"
done
for s in gates interval;do
    python "$s.py" | diff -u "$s.log" -
done
test "$(cat gates.log interval.log|grep -c ' unsat$')" = 29
test "$(cat gates.log interval.log|grep -c ' sat$')" = 12
for f in smt/*.smt2; do
    grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log interval.log
done
echo 'Z3 29 UNSAT, 12 SAT'
for s in closing triples source lab graph controls mobile; do
    python "$s.py" | diff -u "$s.log" -
    echo "$s passed"
done
python figure.py |diff -u orders.svg -
echo 'LAW-0307 verification passed'
