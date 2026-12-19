#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
for x in Scale Contact Sky Exchange;do
 if [[ " $* " != *" --skip-lean "* ]];then
   bash proof.sh "$x" >"$t/$x.log"
   diff -u "$x.log" "$t/$x.log"
   echo "$x Lean passed"
 fi
 if grep -E 'sorryAx|warning|error:' "$x.log";then exit 1;fi
done
test "$(cat Scale.log Contact.log Sky.log Exchange.log|grep -c 'axioms')" = 46
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 19
test "$(grep -c ' sat$' gates.log)" = 19
test "$(ls smt/*.smt2|wc -l)" = 38
for f in smt/*.smt2;do
 grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log
done
echo 'Z3 19 UNSAT 19 SAT, substituted witnesses passed'
cp *.py longest.cpp sn.dat sncov.dat bao.dat "$t/"
for mod in response displaced contact exchange records instrument mass sectors boundary tri sky audit limits;do
 (cd "$t";python "$mod.py" >"$mod.log")
 python compare.py "$mod.log" "$t/$mod.log"
 echo "$mod passed"
done
# Dense 6000-event job can run separately in the extracted density-input.zip.
# By default recompute everything. Check the independently started job's inputs.
if [[ -n "${DENSITY_REPLAY:-}" ]];then
 for f in tri.py density.py longest.cpp tri0125.dat requirements.txt;do cmp "$f" "$DENSITY_REPLAY/$f";done
 cp "$DENSITY_REPLAY"/{density.log,larger*.dat} "$t/"
 echo 'density rerun from separately extracted density-input.zip, identical inputs'
else
 (cd "$t";python density.py >density.log)
fi
python compare.py density.log "$t/density.log"
echo 'density passed'
for f in *.dat;do python arrays.py "$f" "$t/$f";done
python figure.py |diff -u switch.svg -
echo 'LAW-0331 verification passed'
