#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Modes | diff -u Modes.log -; fi
python spectrum.py | diff -u spectrum.log -
echo 'Three-mode spectrum and recoil checks passed'
