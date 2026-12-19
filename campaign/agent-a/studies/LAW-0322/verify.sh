#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Transfer Gate Spectral Mean;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Transfer.log Gate.log Spectral.log Mean.log|grep -c 'depends on axioms')" = 44
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 9
test "$(ls smt/*.smt2|wc -l)" = 26
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 17 UNSAT 9 SAT, substituted witnesses passed'
for mod in route orders exact induce study fit region instruments slow;do
 python "$mod.py" > "$t/$mod.log"
 if [ "$mod" = induce ];then diff -u pilot.log "$t/$mod.log"; echo "pilot passed";continue;fi
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
python figure.py |diff -u screen.svg -
echo 'LAW-0322 verification passed'
