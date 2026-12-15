#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
lean Flux.lean | diff -u Flux.log -
python tests.py | diff -u tests.log -
g++ -O3 -std=c++17 schur.cpp -o "$d/schur"
python dressed.py 128,23 256,29 512,46 1024,64 | diff -u dressed.log -
python verify.py "$d/schur" | diff -u verify.log -
echo 'Verified common and separate Weyl contraction certificates and boost guards'
