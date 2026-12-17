#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 refinement.sha256
for f in local series;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified one-leaf inversion, matched quartic competitor, finite calibration and fourth-order dilution series'
