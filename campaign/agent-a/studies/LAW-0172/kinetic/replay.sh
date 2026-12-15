#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
python3 kernel.py | diff -u kernel.log -
echo 'VERIFIED angular kernel, TT and null transfer and eight Z3 exclusions'
