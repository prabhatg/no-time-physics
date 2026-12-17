#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Moment.lean |diff -u lean.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp witness.py "$d"
(cd "$d";python witness.py)
for f in spectra probes tail;do diff -u "$f.csv" "$d/$f.csv";done
for f in verify resolution smooth uniform meter;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified sharp spectral bounds, smooth calibration rivals and conditional meter costs'
