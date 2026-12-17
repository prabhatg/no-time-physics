#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
lean Slab.lean |diff -u lean.log -
for i in guards profile bulk; do python "$i.py"|diff -u "$i.log" -;done
python spectrum.py |diff -u spectrum.csv -
echo 'Verified opposite walls, residual gap, current, anomaly, winding and photon width obstruction'
