#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
cp design.json make_routes.py commission.py predict.py apparatus.py score.py plot.py "$t"
(cd "$t" && python make_routes.py --out routes.json && python commission.py --out calibration.json && python predict.py --out forecasts.json && python apparatus.py --out raw.json && python score.py --raw raw.json --out scores.json && python plot.py)
for f in routes.json calibration.json forecasts.json raw.json scores.json figure.svg; do
    cmp "$f" "$t/$f"
    sha256sum "$t/$f" | sed 's|  .*/|  |'
done
