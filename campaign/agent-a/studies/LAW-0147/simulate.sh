#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
z3 --version | grep -q 'version 4.15.4 '
for k in freeze prior; do sha256sum -c "$k.sha256"; done
python3 -I p1_independent.py >p1_independent.log
cmp p1_independent.out p1_independent.log
python cubic.py 1110 >cubic1110.log & c=$!
python cubic.py 0111 >cubic0111.log & a=$!
for f in twist limit motion triangular charged observer; do python "$f.py" >"$f.log"; done
lean Transfer.lean >Transfer.log
test "$(grep -c "^'" Transfer.log)" = 34
g++ -std=c++20 -O2 projection.cpp -lgmpxx -lgmp -o ./check
./check >projection.log
wait "$c"
python joint.py >joint.log & j=$!
for f in components1110 local1110; do python "$f.py" >"$f.log"; done
wait "$a"
python witness.py >witness.log
mkdir -p slices
python charts.py >slices.log
python closure.py >closure.log
Singular -q closure.sing | grep -v '^//' >ideals.log
python report0111.py >components0111.csv
test "$(grep -c 'zero,$' components0111.csv)" = 19
python solver.py >solver.log
z3 queries.smt2 >standalone.log
cmp expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 244
test "$(grep -cx sat standalone.log)" = 8
if grep -E 'sorryAx|warning:|error:|unknown|timeout' Transfer.log solver.log standalone.log;then exit 1;fi
wait "$j"
cat joint.log witness.log
tail -1 solver.log
