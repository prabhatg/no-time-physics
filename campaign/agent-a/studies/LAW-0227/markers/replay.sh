#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 motion.sha256
for f in check motion; do python "$f.py" | diff -u "$f.log" -; done
echo 'Verified asynchronous distance, two-anchor timing, shared-count bounds and bent-path controls'
