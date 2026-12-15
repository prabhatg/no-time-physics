#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum -c freeze.sha256 extension.sha256
lean Sector.lean |diff -u Sector.log -
python -B verify.py |diff -u verify.log -
if [ "${1:-}" = --full ];then
 python -B ring.py |diff -u ring.log -
 python -B magnetic.py |diff -u magnetic.log -
fi
echo 'Verified charged winding checks'
