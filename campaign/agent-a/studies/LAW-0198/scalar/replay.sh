#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 matched.sha256 twist.sha256
lean Ring.lean | diff -u lean.log -
python propose.py | diff -u targets.csv -
python verify.py | diff -u verified.log -
python score.py | diff -u scores.log -
python twist.py | diff -u twist.log -
python test.py | diff -u z3.log -
echo "Verified scalar hard-contact rings and balanced momentum intervention"
