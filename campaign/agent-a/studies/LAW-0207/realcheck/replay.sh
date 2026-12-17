#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python algebra.py|diff -u algebra.log -
python exact.py|diff -u trace.log -
python calc.py|diff -u calc.log -
echo 'Verified radiation Ward identity, 30 exact traces, all three physical polarizations and quadrature'
