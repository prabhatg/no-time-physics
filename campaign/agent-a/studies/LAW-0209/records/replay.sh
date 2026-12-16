#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 cases.sha256 audit.sha256
lean Signals.lean |diff -u lean.log -
python formal.py |diff -u formal.log -
python loss.py |diff -u detectors.csv -
python summary.py |diff -u summary.log -
python boost.py |diff -u boost.log -
python hann.py |diff -u hann.csv -
python bath.py |diff -u bath.log -
python moments.py |diff -u moments.log -
python certify.py |diff -u certify.log -
echo "Verified reference transport, independent erasures, mixed frame control and smooth gate audit"
