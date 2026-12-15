#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
python predict.py |diff -u predict.log -
python check.py |diff -u check.log -
python calibrate.py | diff -u calibrate.log -
