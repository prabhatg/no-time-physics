#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 calibration.py
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp common.py forecaster.py decode.py experiment.py id.txt piston-short.json "$stage/"
(cd "$stage" && python3 experiment.py forecast)
cp "$stage"/forecast-*.csv "$stage"/predictions.csv .
if [[ ${1:-all} != forecast ]]; then python3 experiment.py held && python3 score.py; fi
