#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Echo Stress Graph;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Echo.log Stress.log Graph.log|grep -c 'axioms')" = 32
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 13
test "$(ls smt/*.smt2|wc -l)" = 31
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 18 UNSAT 13 SAT, substituted witnesses passed'
cp *.py hops.cpp "$t/"
for mod in source rays quantum material controls star graph coupled bias central mass;do
 (cd "$t";python "$mod.py" >"$mod.log")
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
for f in *.dat;do python arrays.py "$f" "$t/$f";done
python figure.py |diff -u echo.svg -
echo 'LAW-0327 verification passed'
