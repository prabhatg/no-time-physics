#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256 base.sha256 cut.sha256
lean Spin.lean | diff -u spin.log -
python formal.py | diff -u formal.log -
PYTHONPATH=.. python rates.py | diff -u rates.log -
python cut.py | diff -u cut.log -
sha256sum --quiet -c species.sha256
lean Species.lean | diff -u species-lean.log -
PYTHONPATH=.. python species.py | diff -u species.log -
echo "Verified Dirac singlet, boost, sharp UV threshold and Planck window"
