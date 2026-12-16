#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
lean Volume.lean|diff -u lean.log -
python limit.py|diff -u limit.log -
python volume.py |diff -u volume.log -
g++ -shared -fPIC -O3 check.cpp -o "$d/test.so"
python trial.py "$d/test.so" |diff -u allbounds.txt -
grep -v '^3 24 ' allbounds.txt|diff -u bounds.txt -
python scores.py bounds.txt|diff -u scores.csv -
python scores.py allbounds.txt|diff -u all.csv -
echo 'Verified 168 exact matrix residuals and 42 counted geometries'
