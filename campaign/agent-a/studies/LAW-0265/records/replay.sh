#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum -c --quiet design.sha256 top.sha256
python -B compare.py | diff -u compare.log -
echo 'Four-control likelihoods and threshold responses passed'
