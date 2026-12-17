#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Charge.lean
python3 guards.py | diff -u guards.log -
python3 ground.py | diff -u ground.log -
sha256sum -c mobile.sha256 parity.sha256
python3 mobile.py | diff -u mobile.log -
echo 'charged strip replay passed'
