#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python cones.py | diff -u cones.log -
echo 'Verified single-sector cone, overlap, count and energy controls'
