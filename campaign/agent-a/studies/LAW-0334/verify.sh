#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for f in Filter Physics; do
 if [[ " $* " != *" --skip-lean "* ]];then
    bash proof.sh "$f" >"$d/$f.log"
    diff -u "$f.log" "$d/$f.log"
 fi
 if grep -E 'sorryAx|warning|error:' "$f.log";then exit 1;fi
done
test "$(cat Filter.log Physics.log|grep -c 'axioms:')" = 33
if [[ " $* " = *" --skip-lean "* ]];then echo 'Lean logs only, fresh build skipped';else echo 'Lean 33 declarations passed';fi
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 19
test "$(grep -c ' sat$' gates.log)" = 13
test "$(ls smt/*.smt2|wc -l)" = 32
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 19 UNSAT and 13 SAT with ground witnesses passed'
python bound.py | diff -u bound.log -
python cross.py | diff -u cross.log -
cp figure.py bound.py blind.dat ir.dat "$d/"
(cd "$d";python figure.py)
cmp results.svg "$d/results.svg"
echo 'Sealed data, exact bounds and countermodels passed'
if [[ -n "${MAIN_REPLAY:-}" ]]; then
 while read -r f;do cmp "$f" "$MAIN_REPLAY/$f";done < main.inputs
 echo 'Separate main replay inputs identical'
else
 MAIN_REPLAY="$d/core";mkdir "$MAIN_REPLAY"
 cp $(cat main.inputs) "$MAIN_REPLAY/"
 (cd "$MAIN_REPLAY";bash main.sh)
fi
if [[ -n "${IR_REPLAY:-}" ]];then
 for f in ir.py ir_stats.py band.py;do cmp "$f" "$IR_REPLAY/$f";done
 echo 'Separate infrared replay inputs identical'
else
 IR_REPLAY="$d/ir";mkdir "$IR_REPLAY"
 cp ir.py ir_stats.py band.py "$IR_REPLAY/"
 (cd "$IR_REPLAY";python ir.py >ir.dat;python ir_stats.py >ir.log)
fi
python compare.py "$MAIN_REPLAY" "$IR_REPLAY"
if [[ -n "${PP_DATA:-}" && -n "${PP_COV:-}" ]];then
 cp sky-pack.py "$d/"
 (cd "$d";python sky-pack.py "$PP_DATA" "$PP_COV")
 cmp sky-plus.dat "$d/sky-plus.dat";cmp sky-pluscov.dat "$d/sky-pluscov.dat"
 echo 'Repacked original Pantheon+ sources identically'
fi
echo 'LAW-0334 replay passed'
