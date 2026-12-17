#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
for f in shell window; do python -B "$f.py" > "$d/$f.log";done
python -B - "$d" <<'PY'
from pathlib import Path
import sys,math
for name in ['window.log','shell.log']:
    a,b=Path(name).read_text(),(Path(sys.argv[1])/name).read_text()
    for X,Y in zip(a.splitlines(),b.splitlines(),strict=True):
        for i,j in zip(X.split(),Y.split(),strict=True):
            if i==j: continue
            assert math.isclose(float(i),float(j),rel_tol=1e-5,abs_tol=1e-8),(X,Y)
print("Bose shell, response sensitivity and dephasing comparison passed")
PY
