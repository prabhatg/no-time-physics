#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
python -B pulse.py | diff -u pulse.log -
python -B project.py | diff -u project.log -
echo 'Spacetime source, Sauter pulse and magnetic comparison passed'
