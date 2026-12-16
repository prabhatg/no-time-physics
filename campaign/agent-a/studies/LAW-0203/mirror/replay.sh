#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Corner.lean |diff -u lean.log -
python certify.py |diff -u result.log -
python overlap.py |diff -u overlap.log -
echo 'Verified local mirror interaction, doubled spectral windows, color, anomalies and Weisskopf control'
