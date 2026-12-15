#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 higher.sha256 edge.sha256 full.sha256 moment.sha256
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
lean --version
lean Ward.lean
python checks.py > "$work/checks.log"
python rigorous.py > "$work/rigorous.log"
for f in checks.log rigorous.log; do diff -u "$f" "$work/$f"; done
here=$PWD
(cd "$work" && python "$here"/port.py > port.log)
python - "$work" <<'PY'
import sys
import numpy as np
for f in ('site.csv','binding.csv','full.csv'):
    a,b=[np.loadtxt(p+f,delimiter=',',skiprows=1) for p in ('',sys.argv[1]+'/')]
    np.testing.assert_allclose(a,b,rtol=1e-7,atol=1e-7)
PY
cat "$work"/*.log
