#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256
python score.py |diff -u score.log -
python counter.py |diff -u counter.log -
echo 'Verified peak statistics and continuous thermal offset rival'
