#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c exploratory.sha256
lean Spectral.lean|diff -u lean.log -
for name in algebra wave strip front broad; do
 python "$name.py"|diff -u "$name.log" -
done
echo 'Verified BD4 spacelike response, all-length strip trace exclusion and light-front rotations'
