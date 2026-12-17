#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cp modes.py cone.py bridge.py "$d/"
(cd "$d" && python -B modes.py >validation.log)
python -B - "$d" <<'PY'
import sys,numpy as np
from pathlib import Path
d=Path(sys.argv[1])
a,b=[np.loadtxt(x/'spectrum.csv',delimiter=',') for x in (Path('.'),d)]
assert np.allclose(a,b,atol=1e-12,rtol=1e-8)
A=Path('validation.log').read_text().splitlines()
B=(d/'validation.log').read_text().splitlines()
assert len(A)==len(B)
for i,j in zip(A,B):
    assert i.split()[0]==j.split()[0]
    count={'K':5,'k':4,'max_error_logP_tilt_running':3}[i.split()[0]]
    v,w=[np.array(y.split()[-count:],float) for y in (i,j)]
    assert np.allclose(v,w,atol=2e-7,rtol=1e-6)
PY
python -B evidence.py >"$d/evidence.log"
python -B - "$d" <<'PY'
import sys,numpy as np
from pathlib import Path
a=Path('evidence.log').read_text().splitlines()
b=(Path(sys.argv[1])/'evidence.log').read_text().splitlines()
assert len(a)==len(b)
for i,j in zip(a,b):
    if i==j:continue
    assert i.split()[0]==j.split()[0]
    l,r=[np.array(k.split()[1:],float) for k in (i,j)]
    assert np.allclose(l,r,rtol=1e-6,atol=1e-9),(i,j)
PY
echo 'Lighter spectrum, displaced pivot and likelihood comparisons passed'
