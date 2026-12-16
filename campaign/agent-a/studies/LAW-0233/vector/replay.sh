#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python study.py | diff -u study.log -
echo 'Verified tensor and vector signs, cones and finite-frequency controls'
