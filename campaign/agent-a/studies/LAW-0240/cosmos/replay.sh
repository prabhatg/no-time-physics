#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 follow.sha256
python - <<'PY'
from pathlib import Path
import math, re, subprocess, sys
for stem in ['checks','history']:
    expected=Path(stem+'.log').read_text().splitlines()
    actual=subprocess.check_output([sys.executable,stem+'.py'],text=True).splitlines()
    assert len(actual)==len(expected)
    for a,b in zip(expected,actual):
        if a==b:continue
        assert not a.startswith(('arm ','all-pass','NEC '))
        assert len(a.split())==len(b.split())
        for x,y in zip(a.split(),b.split()):
            if x==y:continue
            assert not re.fullmatch('[+-]?[0-9]+',x)
            assert math.isclose(float(x),float(y),rel_tol=5e-5,abs_tol=1e-12),(x,y)
    print('Verified cosmology',stem)
PY
