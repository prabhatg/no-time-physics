#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -ffp-contract=off -fPIC -shared reader.cpp -o "$tmp/reader.so"
python reader.py "$tmp/reader.so" "$tmp/raw.csv"
if [[ -n "${1:-}" ]];then cp "$tmp/raw.csv" "$1";else diff -u raw.csv "$tmp/raw.csv";fi
