#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
here=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.cpp *.hpp "$tmp/"
cd "$tmp"
export PYTHONPATH="$PWD"
python3 export.py >basis.log
python3 last.py >last.log
g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all second.cpp -o second
./second >second.log
python3 check.py >check.log
for file in basis last second check;do diff -u "$here/$file.log" "$file.log";done
echo "Second contraction and controls matched"
python extend.py
g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all eta.cpp -o eta
./eta Y1 >eta.log
python eta_check.py >eta_check.log
for file in eta eta_check;do diff -u "$here/$file.log" "$file.log";done
echo "Seventh Y1 derivative matched"
