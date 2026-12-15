#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256
python exchange.py | diff -u exchange.log -
echo 'charging rival reproduced'
