#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 added.sha256
python test.py | diff -u test.log -
echo "Verified thermal rival and exposure diagnostics"
