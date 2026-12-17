#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256
g++ -std=c++17 -O3 -ffp-contract=off loop.cpp -o "$tmp/loop"
python -B wilson.py "$tmp/loop" |diff -u numbers.log -
python -B cross.py |diff -u cross.log -
python -B guards.py |diff -u guards.log -
lean Hop.lean |diff -u Hop.log -
echo 'Verified tunneling challenge'
