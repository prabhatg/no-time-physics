#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c protocol.sha256
python3 test.py | diff -u check.log -
echo 'VERIFIED scalar and decorated spinor means, six Z3 exclusions'
