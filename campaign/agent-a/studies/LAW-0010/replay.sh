#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp source.csv design.json extract.py predict.py score.py plot.py "$t"
(cd "$t" && python extract.py --source source.csv --out . && python predict.py --out forecasts.json && python score.py --measurements held_measurements.csv --out scores.json && python plot.py)
for f in training.csv held_covariates.csv held_measurements.csv forecasts.json scores.json figure.svg; do
    cmp "$f" "$t/$f"
    sha256sum "$t/$f" | sed 's|  .*/|  |'
done
