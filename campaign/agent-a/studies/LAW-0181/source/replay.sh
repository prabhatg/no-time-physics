#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256
sha256sum -c lapse.sha256
python audit.py | diff -u audit.log -
python lapse.py | diff -u lapse.log -
echo "source audit reproduced"
