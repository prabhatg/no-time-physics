#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extra.sha256
lean Check.lean |diff -u lean.log -
python exact.py |diff -u exact.log -
(python transfer.py |diff -u transfer.log -)&
job=$!
python resolution.py |diff -u resolution.log -
wait "$job"
echo 'Verified common charge, static calibration, fixed and recalibrated contacts, motion, width and equal-static rival'
