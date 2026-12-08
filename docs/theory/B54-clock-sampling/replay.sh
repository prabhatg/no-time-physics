#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
cmp source-meter.json "${1:-../../../experiments/G217/source-meter.json}"
python3 device.py clock
python3 forecast.py
python3 device.py atom
python3 score.py
python3 continuous.py
sha256sum -c numerical.sha256
