#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Stress.lean |diff -u lean.log -
for mod in algebra check ripple; do
 python "$mod.py" |diff -u "$mod.log" -
done
echo 'Verified moving two-channel Hilbert insertion, Schur projection, binding support and transverse ripple discriminator'
