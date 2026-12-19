#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Response Closed Radial;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Response.log Closed.log Radial.log|grep -c 'axioms')" = 38
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 21
test "$(grep -c ' sat$' gates.log)" = 13
test "$(ls smt/*.smt2|wc -l)" = 34
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 21 UNSAT 13 SAT, substituted witnesses passed'
cp *.py parent-mass.txt patch.dat "$t/"
for mod in field probes edges matter shell sphere clock transfer ruler mass;do
 (cd "$t";python "$mod.py" >"$mod.log")
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
for f in *.dat;do python compare.py "$f" "$t/$f";done
python figure.py |diff -u pressure.svg -
echo 'LAW-0326 verification passed'
