#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp "$d/"
(cd "$d"; for s in sjclock sjclock_null; do python "$s.py" > "$s.log"; done) &
clocks=$!
(cd "$d"; for s in sjorders conformal clock; do python "$s.py" > "$s.log"; done) &
pr=$!
(cd "$d"; for s in species audit physical records gauge feedback remote scaling refine sj sjarb; do python "$s.py" > "$s.log"; done) &
sr=$!
if [[ " $* " != *" --skip-lean "* ]];then
 bash proof.sh >"$d/Record.log"
 diff -u Record.log "$d/Record.log"
 echo 'Lean 31 statements passed'
else echo 'Lean log checked, fresh build skipped'; fi
if grep -E 'sorryAx|error:|warning' Record.log; then exit 1;fi
test "$(wc -l <Record.log)" = 31
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 18
test "$(grep -c ' sat$' gates.log)" = 14
test "$(ls smt/*.smt2|wc -l)" = 32
for f in smt/*.smt2; do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log; done
echo 'Z3 18 UNSAT and 14 SAT with ground witnesses passed'
wait "$sr"
wait "$pr"
wait "$clocks"
for f in *.dat *.log; do
 case "$f" in gates.log|Record.log) continue;; esac
 cmp "$f" "$d/$f"
 echo "$f reproduced"
done
if [[ " $* " != *" --skip-figure "* ]];then
 (cd "$d";python figure.py)
 cmp results.svg "$d/results.svg"
 echo 'Figure reproduced'
else echo 'Figure rendering skipped';fi
echo 'All exact tables, synthetic data and numerical logs reproduced byte for byte.'
