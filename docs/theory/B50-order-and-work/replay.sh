#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
root=${1:-../../..}
exps="$root/experiments"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
python3 formal.py
for name in T150 T151 G213 G214; do cmp "$exps/G206/short-records.json" "$exps/$name/short-records.json"; done
python3 read_calibration.py "$exps/G206/short-records.json" "$exps/G209/calibration.csv" "$out/calibration.json"
python3 diamonds.py "$exps/G206/short-records.json" "$out/distance-of-laws.csv"
python3 predict.py "$out/calibration.json" "$out/forecast.csv"
python3 instrument.py intervention-source.json "$out/forecast.csv" "$out/observations.csv"
python3 shell.py "$exps/G206/short-records.json" "$out/shell-forecast.csv"
python3 contact_data.py "$exps" "$out/contact-reconstruction.csv"
python3 records.py "$exps" "$out/shell-forecast.csv" "$out/primary-checks.csv"
python3 freeze.py "$root" "$out/frozen-forecasts.csv"
for name in distance-of-laws.csv calibration.json forecast.csv observations.csv shell-forecast.csv contact-reconstruction.csv primary-checks.csv frozen-forecasts.csv; do cmp "$out/$name" "$name"; done
echo 'Rebuilt local-order, calibration-transfer and archive checks.'
