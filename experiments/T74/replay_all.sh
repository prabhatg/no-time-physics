#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash replay.sh
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
git clone -q -b forecast forecast.bundle "$temp/original"
git -C "$temp/original" fetch -q "$PWD/extension/sector.bundle" refs/heads/sector
test "$(git -C "$temp/original" rev-parse FETCH_HEAD)" = "$(cat extension/commit.txt)"
for file in sector.py protocol.md; do
  git -C "$temp/original" show FETCH_HEAD:"extension/$file" | cmp - "extension/$file"
done
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 extension/sector.py "$temp/sector.csv"
python3 compare_csv.py extension/results.csv "$temp/sector.csv"
PYTHONDONTWRITEBYTECODE=1 python3 criterion.py "$temp/criterion.csv"
python3 compare_csv.py convergence.csv "$temp/criterion.csv"
