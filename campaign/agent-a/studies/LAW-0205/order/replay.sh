#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c --quiet freeze.sha256 follow.sha256
lean Rate.lean | diff -u lean.log -
lean Scale.lean | diff -u scale.log -
python tests.py | diff -u tests.log -
python rate.py | diff -u rate.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -std=c++17 -O3 -fPIC -shared height.cpp -o "$d/height.so"
python ladder.py "$d/height.so" | diff -u ladder.csv -
python bounds.py | diff -u bounds.log -
python follow.py | diff -u follow.log -
echo "Verified spectral intensities, rescalings, old volume panels, new independent density ladder, bath and aperture controls"
