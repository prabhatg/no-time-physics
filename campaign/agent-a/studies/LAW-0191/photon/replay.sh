#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 extension.sha256 inputs.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean --version
lean Transverse.lean
python transcheck.py
bash build.sh "$tmp/trans.so"
python verify.py "$tmp/trans.so"
python -u scan.py "$tmp/trans.so" "$tmp/test.csv"
python - "$tmp/test.csv" <<'PY'
import sys, numpy as np
read=lambda f:np.loadtxt(f,delimiter=',',skiprows=1)
a=read(sys.argv[1])
np.testing.assert_allclose(a,read('radial.csv'),rtol=2e-6,atol=2e-8)
assert a.shape==(120,16) and np.all(a[:,12]<.01)
assert np.all(a[a[:,4]>0,15]>1.03)
PY
