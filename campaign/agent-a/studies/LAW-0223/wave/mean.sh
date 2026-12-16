#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off mean.cpp -o "$tmp/mean"
"$tmp/mean"
