#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Stress Growth;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Stress.log Growth.log|grep -c 'axioms')" = 24
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 16
test "$(grep -c ' sat$' gates.log)" = 8
test "$(ls smt/*.smt2|wc -l)" = 24
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 16 UNSAT 8 SAT, substituted witnesses passed'
for mod in spectrum extras csg growth loss device gauge resolve action comparison order spatial weyl;do
 python "$mod.py" > "$t/$mod.log"
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
python figure.py |diff -u screen.svg -
echo 'LAW-0324 verification passed'
