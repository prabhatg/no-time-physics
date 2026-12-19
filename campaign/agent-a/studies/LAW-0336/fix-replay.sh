#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp ar.py ar_links.cpp response.cpp fix.py fix-zero.dat fix-mass.dat "$d/"
(cd "$d" && python -B fix.py >fix.log)
OPENBLAS_NUM_THREADS=1 python -B - "$d" <<'PY'
from pathlib import Path
import numpy as np,sys,re
d=Path(sys.argv[1])
a,b=(np.loadtxt(p/'fix.dat') for p in (Path('.'),d))
assert a.shape==b.shape==(384,13) and np.isfinite(a).all() and np.isfinite(b).all()
np.testing.assert_allclose(a,b,rtol=2e-6,atol=3e-7)
def parts(p):
    return re.split(r'(?<![\w.])([-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?)(?![\w.])',' '.join((p/'fix.log').read_text().split()))
x,y=map(parts,[Path('.'),d])
assert x[::2]==y[::2]
np.testing.assert_allclose(np.array(x[1::2],float),np.array(y[1::2],float),rtol=2e-6,atol=3e-7)
print('Fixed-subspace test: 384 rows, two rank rules and eight paired hosts passed')
PY
