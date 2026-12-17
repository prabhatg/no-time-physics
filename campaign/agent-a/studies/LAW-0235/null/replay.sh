#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 windows.sha256
python packet.py | diff -u packet.log -
python windows.py | diff -u windows.log -
echo 'Verified finite focusing apertures, sidebands, finite-time leakage and shear rivals'
