#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Cell.lean | diff -u lean.log -
python algebra.py | diff -u algebra.log -
python crossing.py | diff -u crossing.log -
python spectrum.py | diff -u spectrum.log -
echo 'Verified Spin(10) projector, color, seven interacting corner spectra, rival and crossing bounds'
