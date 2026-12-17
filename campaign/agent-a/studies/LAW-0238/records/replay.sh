#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 extra.sha256 finite.sha256
python shear.py |diff -u shear.log -
echo 'Verified observable tensor response and two-sample local rival'
