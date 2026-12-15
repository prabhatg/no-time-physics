#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c extra.sha256
# Restore two trailing spaces to verify the original frozen bytes.
sed '5,6s/$/ /' plan.md | sha256sum | cut -d" " -f1 | diff -u <(cut -d" " -f1 design.sha256) -
python fit.py >/dev/null
lean Share.lean |diff -u lean.log -
python guards.py|diff -u guards.log -
python poles.py |diff -u poles.log -
python independent.py|diff -u independent.log -
python vacuum.py|diff -u vacuum.log -
python compare.py|diff -u compare.log -
echo 'Verified 41 scalar sectors, 38 vacuum controls, two matched-contact challenges and eight-site seams.'
