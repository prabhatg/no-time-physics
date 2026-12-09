#!/usr/bin/env bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python3 run.py forecast
python3 run.py score
gzip -nf forecast.csv paths.csv shots.csv
