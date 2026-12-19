#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Triangle Light;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Triangle.log Light.log|grep -c 'axioms')" = 39
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 12
test "$(ls smt/*.smt2|wc -l)" = 30
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 18 UNSAT 12 SAT, substituted witnesses passed'
cp *.py "$t/"
for mod in tensor cavity order matter probes charge transfer hosts mass;do
 (cd "$t";python "$mod.py" >"$mod.log")
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
for f in *.dat;do python arrays.py "$f" "$t/$f";done
python figure.py |diff -u triangle.svg -
echo 'LAW-0329 verification passed'
