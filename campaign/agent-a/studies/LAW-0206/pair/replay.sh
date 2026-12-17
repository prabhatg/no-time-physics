#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
for f in freeze extension cells; do sha256sum --quiet -c "$f.sha256";done
lean Blocks.lean |diff -u lean.log -
python formal.py |diff -u formal.log -
python spin.py |diff -u spin.log -
(python pair.py |diff -u pair.log -)&
p=$!
(python pair.py control |diff -u control.log - && python cell.py |diff -u cell.log -)&
r=$!
python cuts.py |diff -u cuts.log -
python resolution.py |diff -u resolution.log -
python pauli.py |diff -u pauli.log -
wait "$p"
wait "$r"
echo "Verified two-mode self energy, vertex, exchange and fourth-order shell corrections, width and controls"
