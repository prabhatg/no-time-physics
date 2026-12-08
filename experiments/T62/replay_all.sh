#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash replay.sh
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
git clone -q -b forecast forecast.bundle "$temp/original"
git -C "$temp/original" fetch -q "$PWD/product/control.bundle" refs/heads/product-control
test "$(git -C "$temp/original" rev-parse FETCH_HEAD)" = "$(cat product/commit.txt)"
for file in control.py protocol.md; do
  git -C "$temp/original" show FETCH_HEAD:"product/$file" | cmp - "product/$file"
done
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 product/control.py "$temp/product.csv"
python3 compare_csv.py product/results.csv "$temp/product.csv"
