#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
dir=$(mktemp -d)
trap 'rm -rf "$dir"' EXIT
g++ -std=c++17 -O3 -Wall -Wextra sprinkle.cpp -o "$dir/order"
python3 -B blind.py "$dir/order" > "$dir/cases.csv"
cmp cases.csv "$dir/cases.csv"
python3 -B score.py |diff -u score.log -
python3 -B algebra.py | diff -u algebra.log -
echo 'VERIFIED order, 192 relabeled sets, 11 Z3 queries and lens identities'
