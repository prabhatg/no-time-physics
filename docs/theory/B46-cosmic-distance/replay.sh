#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 compare.py "$out"
cmp intervals.csv "$out/intervals.csv"
cmp joint.csv "$out/joint.csv"
echo "Both DESI DR1 distance tables reproduced."
