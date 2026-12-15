#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256 rows.sha256 sources.sha256 review.sha256 tilt.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ ${1:-} == --full ]];then
    bash sample.sh "$tmp"
    bash tilt.sh "$tmp"
    for a in 0.9 1.1;do cmp "$tmp/$a.dat" "$a.dat";done
    cat "$tmp/0.add" "$tmp/1.add" |cmp - sources.dat
else
    cp cold.dat "$tmp/0"
    cp hot.dat "$tmp/1"
fi
lean Singlet.lean |diff -u Singlet.log -
python3 -B score.py "$tmp" |diff -u score.log -
for s in controls guards derivative review tilt;do python3 -B "$s.py" |diff -u "$s.log" -;done
echo 'Verified color and thermal challenge'
