#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
python guard.py | diff -u guard.log -
lean Facet.lean | diff -u lean.log -
python band.py | diff -u band.log -
echo "Verified joint finite waves, continuous band and two curvature rivals"
