#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256
lean Compact.lean |diff -u lean.log -
python algebra.py|diff -u algebra.log -
python taylor.py|diff -u taylor.log -
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
bash compute.sh "$d" |diff -u lines.log -
python check.py "$d" >"$d/table" 2>"$d/details" || { tail "$d/details";exit 1; }
diff -u cert.csv "$d/table"
python score.py |diff -u scores.csv -
sed -i '1s/1\.99939/1.79939/' "$d/384-8-0/256"
if python check.py "$d" >"$d/out" 2>"$d/bad";then exit 1;fi
grep 'AssertionError' "$d/bad"
echo 'Verified compact link, Taylor witnesses, paired thresholds and 172 positive poles including the energy-dependent brackets.'
