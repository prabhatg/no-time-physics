#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cp "$root/calibration.json" "$root/targets.csv" "$root/forecast.py" "$root/score.py" "$root/figure.py" "$scratch/"
cd "$scratch"
python3 forecast.py
python3 score.py
python3 figure.py
cmp "$root/predictions.json" predictions.json
cmp "$root/scores.csv" scores.csv
python3 - <<'PY'
import xml.etree.ElementTree as ET
assert ET.parse("figure.svg").getroot().tag.endswith("svg")
PY
git init -q "$scratch/check"
git -C "$scratch/check" bundle verify "$root/history.bundle"
git clone -q "$root/history.bundle" "$scratch/provenance"
git -C "$scratch/provenance" fsck --strict
