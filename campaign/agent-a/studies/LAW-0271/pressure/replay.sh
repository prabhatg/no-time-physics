#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
python -B score.py | diff -u score.log -
python -B rivals.py | diff -u rivals.log -
echo 'Field stress, finite-window virial, held-out forecasts and pressure rivals passed'
