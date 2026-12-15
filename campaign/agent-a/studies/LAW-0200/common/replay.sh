#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Shared.lean |diff -u lean.log -
lean Spectral.lean |diff -u spectral-lean.log -
for i in lr spectral covariant;do python "$i.py" |diff -u "$i.log" -;done
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash run.sh "$d"|diff -u sums.csv -
python score.py|diff -u scores.csv -
echo 'Verified 42 logarithmic tests, cone, covariant count and common cut'
