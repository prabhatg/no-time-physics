#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]];then bash ../proof.sh Gauge | diff -u Gauge.log -;fi
python magnetic.py |diff -u magnetic.log -
echo 'Link Ward, paired magnetic response and contact rival passed'
