#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
lean Lens.lean |diff -u Lens.log -
if grep -nE 'sorry|admit|^axiom ' Lens.lean Lens.log;then exit 1; fi
for p in guards lenscheck rival reversal;do python -B "$p.py" |diff -u "$p.log" -;done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B meters.py "$tmp/rows" |diff -u meters.log -
sha256sum "$tmp/rows" |cut -d' ' -f1 |diff -u rows.sha256 -
echo 'Verified meters'
