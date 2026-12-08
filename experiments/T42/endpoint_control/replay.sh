#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c lock.sha256
python3 predict.py "$tmp"
python3 measure.py "$tmp"
cmp forecast.csv "$tmp/forecast.csv"
cmp readout.csv "$tmp/readout.csv"
