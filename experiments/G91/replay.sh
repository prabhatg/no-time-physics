#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
sha256sum -c forecast.sha256
python lock_objects.py verify --manifest G91_lock_objects.json --files .
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
python forecast.py --out "$stage"
python run.py --reference "$stage" --out "$stage"
for csv in "$stage"/*.csv; do cmp "$csv" "$(basename "$csv")"; done
test -s "$stage/G91.svg"
python formal/run.py
