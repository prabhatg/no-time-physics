#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 follow.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 -fPIC -shared -ffp-contract=off links.cpp -o "$d/links.so"
python panel.py "$d/links.so" | diff -u panel.csv -
for m in bound null score; do python "$m.py" | diff -u "$m.log" -; done
echo 'Verified finite-diamond link counts, variance bounds, clock and arm, and hidden veto'
