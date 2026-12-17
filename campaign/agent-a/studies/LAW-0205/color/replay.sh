#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c continuation.sha256
sha256sum --quiet -c string.sha256
lean Flux.lean|diff -u lean.log -
for m in bounds exact zone vortex; do python "$m.py" | diff -u "$m.log" -; done
echo 'Verified local color flux, spin and anomaly controls, Gauss-sector spectral bounds 64 momenta and center-flux proxy'
