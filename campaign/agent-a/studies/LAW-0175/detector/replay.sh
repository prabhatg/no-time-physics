#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 counter.sha256
python test.py | diff -u test.log -
python counter.py | diff -u counter.log -
echo "VERIFIED detector null, angular channels, cubic inverse and invisible tidal profile, 4 Z3 exclusions"
