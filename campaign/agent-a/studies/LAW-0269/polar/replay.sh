#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c protocol.sha256
python -B aperture.py | diff -u aperture.log -
echo 'Photon analyzer checks passed'
