#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 mesh.sha256
lean Bound.lean |diff -u Bound.log -
for f in sharp mesh;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified homogeneous and finite packet bounds, skew rival, spectral line and radial cutoff controls'
