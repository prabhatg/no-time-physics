#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c plan.sha256
lean Compact.lean |diff -u lean.log -
python restrictions.py |diff -u restrictions.log -
python links.py |diff -u links.log -
python axial.py |diff -u axial.log -
echo 'Verified curvature ambiguity, signed stencil recovery and flux controls'
