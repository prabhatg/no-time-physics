#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python apparatus.py design.json vault/seed.txt "$tmp/public.json" "$tmp/truth.json" "$tmp/commitment.json"
cmp public.json "$tmp/public.json"
cmp vault/truth.json "$tmp/truth.json"
cmp issued-commitment.json "$tmp/commitment.json"
python predict.py "$tmp/public.json" "$tmp/forecasts.json"
cmp forecasts.json "$tmp/forecasts.json"
python score.py design.json "$tmp/public.json" "$tmp/truth.json" vault/seed.txt "$tmp/commitment.json"     "$tmp/forecasts.json" forecasts.sha256 "$tmp/results.json"
cmp results.json "$tmp/results.json"
python --version
python -c 'import numpy; print("NumPy", numpy.__version__)'
lean --version
lean TwoWorld.lean
python check_z3.py
printf '%s\n' 'Byte-identical replay of issued data, vault, forecasts and score.'
