#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
output=$(mktemp)
trap 'rm -f "$output"' EXIT
python3 forecast.py > "$output"
diff -u forecasts.json "$output"
python3 independent_check.py
