#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
sha256sum --quiet -c complex.sha256
lean Residue.lean | diff -u lean.log -
for name in guard proof reconstruct contour; do
    python "$name.py" | diff -u "$name.log" -
done
echo "Verified spectral constraints, derivative recovery, shared UV rivals and complex contour"
