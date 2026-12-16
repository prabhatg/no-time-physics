#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared order.cpp -o "$tmp/order.so"
OPENBLAS_NUM_THREADS=1 python simulate.py "$tmp/order.so"
