#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256 extra.sha256
lean Ceiling.lean |diff -u lean.log -
python ward.py |diff -u ward.log -
python test.py |diff -u test.csv -
python test.py soft |diff -u soft.csv -
python test.py hidden |diff -u hidden.csv -
echo 'Verified trace and front test, three rival panels, Ward and curvature checks'
