#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
if [[ $# -gt 0 ]];then raw=$(realpath "$1");fi
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py *.log *.lean "$tmp/"
unzip -q tables.zip -d "$tmp"
cd "$tmp"
if [[ $# -gt 0 ]];then python inputs.py "$raw" | cmp - inputs.json;fi
mv rows.csv expected.csv
python screen.py | diff -u screen.log -
cmp expected.csv rows.csv
python audit.py | diff -u audit.log -
lean Support.lean | diff -u Support.log -
python prior.py | diff -u prior.log -
python smooth.py | diff -u smooth.log -
python cup.py | diff -u cup.log -
echo 'VERIFIED Oxford gate audit and protected down cup on row 1788'
