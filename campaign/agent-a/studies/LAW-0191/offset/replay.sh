#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256
lean Offset.lean | diff -u Offset.log -
python guard.py | diff -u guard.log -
python moment.py | diff -u partial.txt -
python verify.py | diff -u verify.log -
python numerical.py >"$w/numerical.log"
python - "$w/numerical.log" <<'PY'
import sys,numpy as np
def data(file):
    return [float(q) for row in open(file).read().splitlines()[1:] for q in row.split() if q[0].isdigit()]
np.testing.assert_allclose(data(sys.argv[1]),data('numerical.log'),atol=2e-9,rtol=2e-7)
PY
echo "offset OK"
