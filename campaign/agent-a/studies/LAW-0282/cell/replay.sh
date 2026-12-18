#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extra.sha256
python distinct.py |diff -u distinct.log -
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Pair |diff -u Pair.log -;fi
echo 'Mixed simplex Haar and fourth-order contractions passed'
