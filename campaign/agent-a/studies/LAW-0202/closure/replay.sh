#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
lean Change.lean|diff -u lean.log -
python check.py|diff -u check.log -
python mass.py|diff -u mass.csv -
echo 'Verified orthogonal lift, full first-order exchange, second-order correction and 44 pole and residue intervals'
