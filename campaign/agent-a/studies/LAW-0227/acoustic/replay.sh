#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 tilt.sha256
python peaks.py | diff -u peaks.log -
echo 'Acoustic transfer, constant-gain control and tilted rival passed'
