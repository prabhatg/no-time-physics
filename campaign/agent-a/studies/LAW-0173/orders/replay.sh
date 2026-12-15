#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp prior.dat nested.py path.py "$tmp/"
(cd "$tmp" && python3 path.py >path.log && python3 nested.py >nested.log)
for product in path.log nested.log windows.dat pairs.dat; do diff -u "$product" "$tmp/$product"; done
echo 'VERIFIED nested 24 x 3 diamonds, pair and joint controls, spacelike path extension'
