#!/usr/bin/env bash
# Agent B: verify.sh without the figure step (figure.py needs matplotlib, not installed here;
# installing it needs the user's yes). Every numerical log and table is still compared byte for byte.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c MANIFEST.sha256
echo 'Manifest passed'
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.cpp "$d/"
(cd "$d"; python ensemble.py > ensemble.log) &
ensemble_pid=$!
(cd "$d"; g++ -std=c++17 -O3 -ffp-contract=off sample.cpp -o sample; ./sample >sample.dat; python diagnose.py >diagnose.log) &
sample_pid=$!
if [[ " $* " != *" --skip-lean "* ]];then
 bash proof.sh > "$d/Junction.log"
 diff -u Junction.log "$d/Junction.log"
 echo 'Lean 24 theorem checks passed'
else echo 'Using archived Lean log only';fi
if grep -E 'sorryAx|warning|error:' Junction.log;then exit 1;fi
test "$(wc -l <Junction.log)" = 24
python gates.py | diff -u gates.log -
test "$(grep -c ' unsat$' gates.log)" = 14
test "$(grep -c ' sat$' gates.log)" = 12
test "$(ls smt/*.smt2|wc -l)" = 26
for f in smt/*.smt2;do grep -Fxq "$(basename "$f" .smt2) $(z3 "$f")" gates.log;done
echo 'Z3 14 UNSAT and 12 SAT with ground witnesses passed'
(cd "$d"; for s in junction waves review_math review_physics gauge spectrum thermal resources order singular connected null conformal;do python "$s.py" >"$s.log";done)
wait "$sample_pid"
wait "$ensemble_pid"
for f in *.dat *.log;do
 case "$f" in gates.log|Junction.log)continue;;esac
 cmp "$f" "$d/$f"
 echo "$f reproduced"
done
echo 'All numerical logs, exact tables and synthetic data reproduced byte for byte.'
