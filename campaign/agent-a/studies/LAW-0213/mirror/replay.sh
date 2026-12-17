#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 patch.sha256
lean Patch.lean|diff -u lean.log -
for m in tests certificate;do python "$m.py"|diff -u "$m.log" -; done
echo 'Verified seven nonlocal Spin(10) corner gaps, patch bounds, full Fock controls and slope'
