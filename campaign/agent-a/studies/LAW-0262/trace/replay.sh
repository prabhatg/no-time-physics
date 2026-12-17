#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 follow.sha256 drag.sha256 b562.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp *.py *.csv *.cpp "$d/"
(
cd "$d"
g++ -O3 -std=c++17 evolve.cpp -o evolve
g++ -O3 -std=c++17 line.cpp -o line
python table.py >table.log
./evolve >evolve.log &
p=$!
./line >line.log
python periodic.py >periodic.log
python gates.py >gates.log
python bound.py >bound.log
wait "$p"
) &
p=$!
if [[ ${1:-} != --skip-lean ]];then
 bash proof.sh | diff -u Thermal.log -
fi
wait "$p"
for l in table evolve line periodic gates bound; do diff -u "$l.log" "$d/$l.log";done
test "$(grep -c axioms Thermal.log)" -eq 14
test "$(grep -c ' unsat$' gates.log)" -eq 6
test "$(grep -c ' sat$' gates.log)" -eq 4
echo 'Verified trace budget, misalignment and nonlinear self-resonance'
