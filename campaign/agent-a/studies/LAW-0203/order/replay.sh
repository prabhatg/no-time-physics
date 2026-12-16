#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c --quiet freeze.sha256 rival.sha256 spectrum.sha256 refinement.sha256
lean Gauge.lean |diff -u lean.log -
python rival.py |diff -u rival.log -
python masks.py |diff -u masks.log -
python panel.py |diff -u data.log -
python count.py <data.log |diff -u count.log -
python spectrum.py |diff -u spectrum.log -
python refinement.py |diff -u refinement.log -
echo "Verified independent duration and radar, held-out orders, spectral bath and conformal rivals"
