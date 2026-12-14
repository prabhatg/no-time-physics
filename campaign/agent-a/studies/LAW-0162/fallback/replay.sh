#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c design.sha256 follow.sha256 pair.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
g++ -O3 -std=c++17 enum.cpp -o "$d/screen"
(cd "$d" && ./screen) | diff -u enum.log -
cmp "$d/survivors.csv" survivors.csv
python verify.py | diff -u verify.log -
python pairs.py | diff -u pairs.log -
lean Screen.lean | diff -u Screen.log -
echo 'VERIFIED split and twisted tetraquadric screens'
