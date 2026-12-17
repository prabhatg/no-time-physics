#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256
python matter.py | diff -u matter.log -
echo "Verified conditional odd spin-two oscillations, cold benchmark and no H=m crossing"
