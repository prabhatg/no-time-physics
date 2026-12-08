#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q -b protocol protocol.bundle "$tmp/locked"
test "$(git -C "$tmp/locked" rev-parse HEAD)" = "$(cat protocol.commit)"
cmp protocol.md "$tmp/locked/protocol.md"
cmp inputs.json "$tmp/locked/inputs.json"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 run.py "$tmp/observations.csv"
python3 - "$tmp" observations.csv <<'PYTHON'
import csv,math,sys
from pathlib import Path
def read(path):
    with path.open() as f: return list(csv.DictReader(f))
for name in sys.argv[2:]:
    a,b=read(Path(name)),read(Path(sys.argv[1])/name)
    assert len(a)==len(b)
    for x,y in zip(a,b):
        assert x.keys()==y.keys()
        for k in x:
            if x[k]!=y[k]:
                assert math.isclose(float(x[k]),float(y[k]),rel_tol=1e-8,abs_tol=1e-10),(k,x[k],y[k])
PYTHON
