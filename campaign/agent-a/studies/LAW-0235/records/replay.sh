#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 source.sha256 pairs-plan.sha256 pairs-extra.sha256
python static.py | diff -u static.log -
python pairs.py | diff -u pairs.log -
echo 'Verified static phase, flux ruler, two held-out radial light times and calibration rivals plus paired ratio inversion'
