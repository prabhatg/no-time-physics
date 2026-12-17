#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 records.sha256
python -B tracks.py | diff -u tracks.log -
echo 'Two-daughter widths, tree Higgs recoil and matched-gap controls passed'
