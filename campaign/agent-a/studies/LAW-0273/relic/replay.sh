#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extension.sha256
python -B yields.py | diff -u yields.log -
echo 'Bino admixture and conversion controls passed'
