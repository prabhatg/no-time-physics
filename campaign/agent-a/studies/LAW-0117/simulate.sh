#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in freeze extension close; do sha256sum -c "$f.sha256"; done
python run.py
python readers.py >readers.log
python sweep.py
python transfer.py >transfer.log
python close.py
python solver.py >solver.log
python audit.py >audit.log
python certificates.py >Counts.lean
lean Counts.lean >counts.log
lean Receiver.lean >lean.log
test "$(grep -c "^'Counts" counts.log)" = 5
test "$(grep -c "^'Receiver" lean.log)" = 14
if grep -E 'sorryAx|error:|warning:|unknown|timeout' lean.log counts.log solver.log audit.log; then exit 1; fi
python plot.py
cat readers.log transfer.log solver.log audit.log
