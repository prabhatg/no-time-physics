#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
root=${1:-../../..}
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
exps="$root/experiments"
python3 formal.py
python3 independent.py "$exps/G217/meter-raw.csv" "$out"
python3 shelf_validation.py "$out/shelf-forecasts.csv" "$out/meter-fit.csv" "$out/shelf-validation.csv"
python3 atom.py "$out/meter-fit.csv" "$exps/T160/design.json" "$out/atom-forecasts.csv"
python3 bank.py "$exps" "$out/bank-checks.csv"
python3 async_check.py "$exps" "$out/async-checks.csv"
python3 primary.py "$exps" "$out" "$out/primary-checks.csv"
python3 material.py "$exps" "$out/material-checks.csv"
python3 freeze.py "$root" "$out/frozen-forecasts.csv"
for name in meter-fit shelf-forecasts shelf-validation atom-forecasts bank-checks async-checks primary-checks material-checks frozen-forecasts; do cmp "$out/$name.csv" "$name.csv"; done
echo 'Rebuilt all nine numerical tables and verified twenty experiment histories.'
