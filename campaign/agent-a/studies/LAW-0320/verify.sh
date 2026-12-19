#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Response Closure Cells;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Response.log Closure.log Cells.log|grep -c 'depends on axioms')" = 38
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 36
test "$(grep -c ' sat$' gates.log)" = 21
test "$(ls smt/*.smt2|wc -l)" = 57
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 36 UNSAT 21 SAT, substituted witnesses passed'
for mod in field audit instruments heating common controls;do
 python "$mod.py" > "$t/$mod.log"
 name=$mod
 if [ "$mod" = instruments ];then name=echo;fi
 python compare.py "$name.log" "$t/$mod.log"
 echo "$mod passed"
done
python figure.py |diff -u screen.svg -
echo 'LAW-0320 verification passed'
