#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 meter_apparatus.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp common.py calibrate.py physics.py forecast.py ledger.py experiment.txt short-records.json meter-raw.csv "$tmp/"
(cd "$tmp" && python3 calibrate.py && python3 forecast.py)
cp "$tmp/source-meter.json" "$tmp/predictions.csv" "$tmp/sensitivity.csv" .
if [[ ${1:-all} != forecast ]]; then
    python3 observe.py
    python3 score.py
fi
