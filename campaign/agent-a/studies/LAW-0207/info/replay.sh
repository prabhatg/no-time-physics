#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet freeze.sha256 extra.sha256 rival.sha256
lean Limit.lean |diff -u lean.log -
python formal.py |diff -u formal.log -
python joint.py |diff -u joint.log -
python classifier.py |diff -u classifier.log -
python masks.py |diff -u masks.csv -
python cases.py |diff -u cases.log -
python rival.py |diff -u rival.log -
echo "Verified joint record bounds, reversal, thermal accounting and unsampled center"
