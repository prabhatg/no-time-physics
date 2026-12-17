#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 response.sha256 ew.sha256
python -B gas.py | diff -u gas.log -
echo 'Thermal endpoint, barrier, Higgs response and occupation controls passed'
