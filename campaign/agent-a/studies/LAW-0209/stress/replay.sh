#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Core.lean|diff -u lean.log -
for name in algebra core breit; do
 python "$name.py"|diff -u "$name.log" -
done
echo 'Verified matched Coulomb core stress, virial, surface term and transverse sensitivity'
