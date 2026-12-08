#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
root=$(realpath "${1:-../../..}")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
exps="$root/experiments"
python3 predict.py "$tmp"
python3 witness.py "$tmp/shelf-predictions.csv" "$tmp/shelf-check.csv"
python3 gravity.py "$exps/G227" "$tmp"
python3 material.py "$exps/G233/design.json" "$tmp/mechanics-forecast.csv"
python3 instruments.py "$exps" "$tmp" gravity
python3 instruments.py "$exps" "$tmp" material
python3 flux.py "$exps" "$tmp/flux-checks.csv"
python3 arrivals.py "$exps" "$tmp/arrival-checks.csv"
python3 intervals.py "$exps/T171" "$tmp/interval-checks.csv"
python3 bridge_check.py "$exps/G231/grants.csv" "$root/docs/theory/B58-clock-transfer" "$tmp/bridge-checks.csv"
python3 counts.py "$exps" "$tmp/comparison-counts.csv"
python3 freeze.py "$root" "$tmp/forecast-histories.csv"
for file in ./*.csv; do cmp "$file" "$tmp/$(basename "$file")"; done
echo 'Verified all 20 forecast histories and regenerated all independent scientific tables.'
