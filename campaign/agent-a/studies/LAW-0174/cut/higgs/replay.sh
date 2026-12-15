#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256
python rg.py | diff -u rg.log -
echo 'VERIFIED Higgs curvature running, growth and 7 Z3 exclusions'
