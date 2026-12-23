#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c MANIFEST.sha256 --quiet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -V
python -c 'import numpy,scipy,z3;print(numpy.__version__,scipy.__version__,z3.get_version_string())'
if [[ ${1:-} != --skip-lean ]]; then
  lean Work.lean > "$tmp/raw"
  grep "^'L446" "$tmp/raw" > "$tmp/Work.log"
  diff -u Work.log "$tmp/Work.log"
fi
cp *.py "$tmp/"
base=$PWD
cd "$tmp"
for model in solver exchange clocks direction; do python "$model.py" > "$model.log"; done
python plot.py
for f in solver.log response.svg direction.log; do diff -u "$base/$f" "$f"; done
python - "$base" <<'PY'
from pathlib import Path
import sys,math
import numpy as np
for name in ['exchange.log','clocks.log']:
    a,b=[Path(d,name).read_text().split() for d in ('.',sys.argv[1])]
    assert len(a)==len(b)
    for x,y in zip(a,b):
        if x!=y:
            assert math.isclose(float(x),float(y),rel_tol=2e-6,abs_tol=1e-28),(x,y)
    print('matched',name)
a,b=[np.loadtxt(Path(d,'motion.csv'),delimiter=',',skiprows=1) for d in ('.',sys.argv[1])]
assert a.shape==b.shape==(401,6) and np.max(abs(a-b))<1e-9
print('matched solver, checks and figure')
PY
