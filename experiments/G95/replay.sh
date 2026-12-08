#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c forecast.sha256
python lock_objects.py verify --manifest G95_lock_objects.json --files .
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python calibrate.py --out "$d"
python forecast.py --calibration "$d" --out "$d"
python run.py --reference "$d" --out "$d"
for f in "$d"/*.csv; do cmp "$f" "$(basename "$f")"; done
test -s "$d/G95.svg"
