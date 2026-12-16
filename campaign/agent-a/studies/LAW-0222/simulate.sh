#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared layers.cpp -o "$tmp/layers.so"
python sprinkle.py "$tmp/layers.so"
