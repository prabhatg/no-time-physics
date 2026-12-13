#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c freeze.sha256
sha256sum -c extra.sha256
for name in shells dynamics meters pinch action work kernel; do python "$name.py" >"$name.log"; done
python adversary.py >solver.log
z3 queries.smt2 >standalone.log
diff -u expected.log standalone.log
test "$(grep -cx unsat standalone.log)" = 44
test "$(grep -cx sat standalone.log)" = 9
for f in Spectrum Engine; do lean "$f.lean" >"$f.log"; done
test "$(cat Spectrum.log Engine.log | grep -c "^'")" = 31
if grep -Ei 'unknown|sorryAx|warning:|error:|timeout' Spectrum.log Engine.log solver.log standalone.log; then exit 1; fi
python figure.py
cat shells.log dynamics.log meters.log pinch.log action.log work.log kernel.log solver.log Spectrum.log Engine.log
