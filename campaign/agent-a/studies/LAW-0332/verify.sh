#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for f in Response Pole Cycle;do
 if [[ " $* " != *" --skip-lean "* ]];then
    bash proof.sh "$f" > "$t/$f.log"
    diff -u "$f.log" "$t/$f.log"
    echo "$f Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$f.log";then exit 1;fi
done
test "$(cat Response.log Pole.log Cycle.log|grep -c 'axioms:')" = 32
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 17
test "$(grep -c ' sat$' gates.log)" = 13
test "$(ls smt/*.smt2|wc -l)" = 30
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 17 UNSAT 13 SAT with ground witnesses passed'
cp *.py "$t/"
for f in certify spectra drive bridge flux release motion steps doubling cost;do
 (cd "$t";python "$f.py" > "$f.log")
 python compare.py "$f.log" "$t/$f.log"
 echo "$f passed"
done
(cd "$t";python figure.py) | diff -u witness.svg -
echo 'Figure passed. LAW-0332 verification passed'
