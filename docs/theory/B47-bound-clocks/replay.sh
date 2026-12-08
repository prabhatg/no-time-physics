#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cmp source-forecast.csv "${1:-../../../experiments/T142/forecast-words.csv}"
cmp source-observed.csv "${2:-../../../experiments/T142/capture-words.csv}"
python3 acquire.py
python3 forecast.py source-forecast.csv
python3 observe.py source-observed.csv
python3 diagnostics.py source-forecast.csv source-observed.csv
python3 plot.py
sha256sum -c numerical.sha256
