#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 arrow.sha256
lean Reading.lean |diff -u Reading.log -
if grep -nE 'sorry|admit|^axiom ' Reading.lean Reading.log;then exit 1;fi
for p in guard geometry;do python -B "$p.py" |diff -u "$p.log" -;done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B ruler.py "$tmp/pairs" |diff -u ruler.log -
sha256sum "$tmp/pairs" |cut -d' ' -f1 |diff -u pairs.sha256 -
if (( $# )); then
    base=$1
    grep '  8-12-' ../fields/streams.sha256 |(cd "$base"; sha256sum -c --quiet -)
else
    base=$tmp
    bash generate.sh "$base"
fi
for p in arrow response axis;do python -B "$p.py" "$base" |diff -u "$p.log" -;done
echo 'Verified clock and ruler challenges'
