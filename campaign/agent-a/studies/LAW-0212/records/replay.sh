#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Transfer.lean |diff -u lean.log -
python panel.py |diff -u shots.csv -
for x in check mechanism; do python "$x.py"|diff -u "$x.log" -;done
echo 'Verified reciprocal interval and arm transfers, common gain rival, pairwise sampling and entropy'
