#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Shell.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.py panel.csv "$tmp"
(cd "$tmp" && python trial.py)
for f in scores sites;do cmp "$tmp/$f.csv" "$f.csv";done
for f in check follow bins;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified finite oscillator shells, thermal reading costs and simultaneous risk'
