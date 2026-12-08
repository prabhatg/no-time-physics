#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cp "$root/calibration.json" "$root/free_range_fits.csv" "$root/forecast.py" "$root/score.py" "$root/capture.json" "$scratch/"
cd "$scratch"
python3 forecast.py
python3 score.py
for target in predictions.json scores.csv pole_inversion.json
do
    cmp "$root/$target" "$target"
done
git init -q "$scratch/check"
git -C "$scratch/check" bundle verify "$root/history.bundle"
git clone -q "$root/history.bundle" "$scratch/provenance"
git -C "$scratch/provenance" fsck --strict
