#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 followup.sha256
python check.py | diff -u check.log -
python reader.py | diff -u draws.csv -
echo 'Six wave chords, intensity inversions, exposure and scale rivals passed'
