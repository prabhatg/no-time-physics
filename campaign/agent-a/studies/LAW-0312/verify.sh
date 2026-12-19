#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c *.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
if [[ " $* " != *" --skip-lean "* ]];then
  bash proof.sh Screen | diff -u Screen.log -
  echo 'Lean recompiled'
fi
if grep -E 'warning|sorryAx|error:' Screen.log;then exit 1;fi
test "$(grep -c 'axioms' Screen.log)" = 15
python gates.py|diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 31
test "$(grep -c ' sat$' gates.log)" = 8
test "$(ls smt/*.smt2|wc -l)" = 39
for f in smt/*.smt2;do
  grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 31 UNSAT, 8 SAT'
g++ -std=c++17 -O3 -shared -fPIC links.cpp -o "$t/links.so"
for mod in induced glue three fermion orders scalar rectangle source crossed audit;do
  python "$mod.py" "$t/links.so" > "$t/$mod.log"
  python compare.py "$mod.log" "$t/$mod.log"
  echo "$mod passed"
done
python figure.py | diff -u screen.svg -
echo 'LAW-0312 verification passed'
