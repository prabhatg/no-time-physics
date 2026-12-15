#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
lean Diamond.lean | diff -u Diamond.log -
python checks.py | diff -u checks.log -
python shape.py | diff -u shape.log -
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
python entropy.py > "$temp/samples.dat"
python scores.py "$temp/samples.dat" > "$temp/scores.log"
python audit.py > "$temp/audit.log"
python - "$temp" <<'PY'
from math import isclose
from pathlib import Path
import sys
for name in ['samples.dat','scores.log','audit.log']:
    a=Path(name).read_text().splitlines()
    b=(Path(sys.argv[1])/name).read_text().splitlines()
    assert len(a)==len(b)
    for line,(orig,run) in enumerate(zip(a,b),1):
        assert len(orig.split())==len(run.split())
        for i,(x,y) in enumerate(zip(orig.split(),run.split())):
            if x==y:continue
            if name=='samples.dat':assert i>=9,(name,line,x,y)
            assert isclose(float(x),float(y),rel_tol=2e-7,abs_tol=3e-6),(name,line,x,y)
    print(name,'verified',len(a),'lines')
PY
