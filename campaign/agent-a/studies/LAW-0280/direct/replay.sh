#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
python - <<'PY'
from pathlib import Path
import subprocess, sys
for case in ('determinant','uniform'):
    fresh = subprocess.check_output([sys.executable, case+'.py'], text=True).splitlines()
    old = Path(case+'.log').read_text().splitlines()
    assert len(old) == len(fresh)
    assert old[0] == fresh[0]
    for a,b in zip(old[1:],fresh[1:]):
        for x,y in zip(a.split(), b.split(), strict=True):
            assert x == y or abs(float(x)-float(y)) < 2.e-9, (x,y)
print("Direct periodic determinants and exact uniform-link check passed")
PY
