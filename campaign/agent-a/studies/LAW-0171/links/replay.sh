#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++17 -fPIC -shared fano.cpp -o "$tmp/fano.so"
python3 check.py "$tmp/fano.so"
