#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 score-freeze.sha256 variance-freeze.sha256
python audit.py | diff -u audit.log -
python layer.py | diff -u layer.log -
echo "Verified order projection, Bernstein radii, twenty designs and layer scores"
