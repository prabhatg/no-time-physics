#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 duration.sha256 info.sha256
for n in untagged finite fisher; do python "$n.py" | diff -u "$n.log" -; done
echo 'Verified untagged pulse, count coverage, finite-duration discrimination and triple information'
