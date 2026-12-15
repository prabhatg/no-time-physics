#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Pulse.lean |diff -u Pulse.log -
python -B audit.py |diff -u audit.log -
for test in pulse screen;do
  python -B "$test.py"|diff -u "$test.dat" -
done
python -B score.py |diff -u score.log -
echo 'Retarded contour replay passed'
