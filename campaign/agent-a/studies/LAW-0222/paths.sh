#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared paths.cpp -o "$tmp/layers.so"
python paths.py "$tmp/layers.so"
