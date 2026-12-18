#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c frozen.sha256 earlier.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++17 -Wall -o "$tmp/finite" finite.cpp
"$tmp/finite" > "$tmp/finite.log"
python earlier.py > "$tmp/earlier.log"
python check.py "$tmp/finite.log" "$tmp/earlier.log"
