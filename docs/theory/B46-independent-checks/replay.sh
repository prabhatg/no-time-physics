#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
root=${1:-../../..}
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 instruments.py "$root/experiments" > "$out/instruments.txt"
python3 frozen_forecasts.py "$root" > "$out/forecasts.txt"
cmp "$out/instruments.txt" instruments.txt
cmp "$out/forecasts.txt" forecasts.txt
echo 'Verified all 20 numerical-forecast histories and the independent instrument checks.'
