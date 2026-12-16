#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python packet.py | diff -u packet.log -
echo 'Checked reciprocal finite packets, drift, erasure and gapped trace exclusion'
