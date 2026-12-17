#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 feedback.sha256
for k in projection feedback finite; do python -B "$k.py" | diff -u "$k.log" -; done
echo 'Dirac gauge projection, scalar thresholds and finite contrast passed'
