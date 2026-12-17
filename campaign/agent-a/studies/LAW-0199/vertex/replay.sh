#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
lean Filter.lean |diff -u lean.log -
python guard.py |diff -u guards.log -
python mass.py |diff -u mass.log -
python response.py |diff -u responses.csv -
python verify.py |diff -u verify.log -
python mixed.py |diff -u mixed.log -
echo 'Verified bulk coupling rivals, tagged two-body discriminator and off-axis failure'
