#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
root=$(realpath "${1:-../../..}")
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
e="$root/experiments"
python3 residence.py "$e/G237/g227-source.json" "$out/residence-forecasts.csv"
python3 recurrence.py "$e/G237/g227-source.json" "$out/recurrence-forecasts.csv"
python3 windings.py "$e/G238" "$out/winding-forecasts.csv"
python3 windings.py "$e/G238" "$out/winding-checks.csv" --check
python3 piston.py "$e/T174" "$out"
python3 gauge.py "$e" "$out/gauge-checks.csv"
python3 pickup.py "$e/T178" "$out/pickup-checks.csv"
python3 material.py "$e/T180" "$out"
python3 material_check.py "$e" "$out"
python3 transfer.py "$e/G237" "$root/docs/theory/B62-local-records" "$out/remote-checks.csv"
python3 counts.py "$e" "$out/score-counts.csv"
python3 histories.py "$root" "$out"
for file in ./*.csv; do cmp "$file" "$out/$(basename "$file")"; done
echo 'Verified all twenty scoped histories and regenerated the independent checks.'
