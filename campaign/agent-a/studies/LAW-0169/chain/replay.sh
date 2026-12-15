#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256 cal.sha256 challenge.sha256 --quiet
src=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
g++ -O3 -std=c++17 -Wall -Wextra "$src/clock.cpp" -o clock
python3 -B "$src/run.py" ./clock cal | diff -u "$src/cal.log" -
cmp cal.csv "$src/cal.csv"
cmp offset.txt "$src/offset.txt"
python3 -B "$src/run.py" ./clock test >test.log
cmp test.csv "$src/test.csv"
diff -u "$src/test.log" test.log
python3 -B "$src/audit.py" | diff -u "$src/audit.log" -
echo 'VERIFIED 608 calibration, 576 held-out sets, 2 Z3 exclusions and 2 witnesses'
