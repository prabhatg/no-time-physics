#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256
python - <<'PY'
from pathlib import Path
import sys,math,subprocess
a=Path("cycle.log").read_text().splitlines()
b=subprocess.check_output([sys.executable,"cycle.py"],text=True).splitlines()
assert len(a)==len(b) and a[:6]==b[:6]
for s,t in zip(a,b):
    assert len(s.split())==len(t.split())
    for x,y in zip(s.split(),t.split()):
        if x==y:continue
        assert math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=1e-11),(x,y)
print("Verified relational echo, charge, pointer, reset rank, hidden occupation and work controls")
PY
