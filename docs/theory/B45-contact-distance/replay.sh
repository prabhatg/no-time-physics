#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 device.py
python3 forecast.py
python3 held.py
python3 topology_check.py "${1:-../../../experiments/G197/rod-bonds.csv}"
sha256sum -c numerical.sha256
