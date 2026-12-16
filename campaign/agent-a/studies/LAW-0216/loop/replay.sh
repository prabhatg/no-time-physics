#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Strip.lean |diff -u Strip.log -
python cut.py |diff -u cut.log -
python loop.py |diff -u loop.log -
echo 'Verified charged strip, mixed link poles and two shifted nonforward scalar loops'
