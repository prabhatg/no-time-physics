#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256 mirror.sha256 background.sha256 cross.sha256
lean Contact.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
python generate.py |diff -u predictions.csv -
python cross.py |diff -u cross.csv -
python source.py |diff -u operators.json -
python verify.py predictions.csv operators.json |tee "$tmp/report" |diff -u verify.log -
python ward.py cross.csv |diff -u ward.log -
cat "$tmp/report"
head -8 ward.log
sed '2s/,[0-9]*$/,0/' cross.csv >"$tmp/false"
if python ward.py "$tmp/false" >"$tmp/log" 2>&1;then exit 1;fi
grep -q AssertionError "$tmp/log"
sed '2s/,[0-9]*$/,0/' predictions.csv >"$tmp/false"
if python verify.py "$tmp/false" operators.json >"$tmp/log" 2>&1;then exit 1;fi
grep -q AssertionError "$tmp/log"
echo 'Rejected forged density and quartic certificates'
