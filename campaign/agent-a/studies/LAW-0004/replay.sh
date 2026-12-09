#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
cp predict.py apparatus.py score.py plot.py design.json "$tmpdir"
(cd "$tmpdir" && python predict.py --out forecasts.json && python apparatus.py --out raw.json && python score.py --raw raw.json --out scores.json && python plot.py)
for item in forecasts.json raw.json scores.json figure.svg; do
  cmp "$item" "$tmpdir/$item"
  sha256sum "$tmpdir/$item" | sed 's|  .*/|  |'
done
