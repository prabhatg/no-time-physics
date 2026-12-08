#!/usr/bin/env bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg LC_ALL=C
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../.." && pwd)
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cd "$stage"
cp "$here"/*.py .
cp "$root/experiments/T122/"{short-records.json,plan.json} .
cmp line.py "$root/experiments/G188/instrument.py"
cmp reunion.py "$root/experiments/T122/predict.py"
python3 short_source.py "$root/experiments/T124"
python3 acquire.py
python3 fit_predict.py
python3 score.py "$root/experiments"
python3 figure.py
for name in short-records.json plan.json replica-words.csv short-electrical.csv fits.csv bench-forecast.csv clock-forecast.csv.gz bench-scores.csv clock-scores.csv bin-scores.csv.gz figure.svg; do
  cmp "$name" "$here/$name"
done
