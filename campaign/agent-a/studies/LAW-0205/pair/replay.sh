#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
for f in freeze extra review; do sha256sum --quiet -c "$f.sha256";done
lean Ward.lean |diff -u lean.log -
python formal.py |diff -u formal.log -
python spin.py |diff -u spin.log -
python vertex.py |diff -u vertex.log -
python review.py |diff -u review.log -
python cuts.py |diff -u cuts.log -
(python cell.py |diff -u cell.log -)&
pid=$!
python matching.py |diff -u matching.log -
wait "$pid"
echo "Verified covariant recoil, 30 shells, vertex cut, matching, cell challenge and two-vector channel"
