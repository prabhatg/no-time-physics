#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
unset PYTHONOPTIMIZE
cd "$tmp"
python3 -B "$here/export.py" >basis.log
g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$here/charged.cpp" -o charged
./charged >charged.log
diff -u "$here/charged.log" charged.log
echo "Charged cochains, pivots and Toeplitz ranks matched"
