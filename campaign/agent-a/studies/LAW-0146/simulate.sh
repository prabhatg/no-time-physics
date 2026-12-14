#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -c 'import z3; assert z3.get_version_string()=="4.15.4"'
z3 --version | grep -q "version 4.15.4 "
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
python higher.py >trace.log & h=$!
python obstruction.py >obstruction.log & o=$!
python cup.py >cup.log & c=$!
for f in surface history strict;do python "$f.py" >"$f.log";done
wait "$c"
python solver.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 22
test "$(grep -cx sat standalone.log)" = 14
lean Rank.lean >Rank.log
test "$(grep -c "^'" Rank.log)" = 14
if grep -E 'sorryAx|warning:|error:|unknown|timeout' Rank.log solver.log standalone.log;then exit 1;fi
python chart.py
wait "$o"
wait "$h"
test "$(wc -l <quadratic.csv)" = 1
grep 'Serre rank\|cubic trace' trace.log
grep 'raw products' obstruction.log
grep 'map space' cup.log
tail -1 solver.log
