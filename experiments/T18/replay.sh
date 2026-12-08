#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c protocol_inputs.sha256
sha256sum -c forecast.sha256
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
python forecast.py --out "$tmpdir"
python run.py --reference "$tmpdir" --out "$tmpdir"
python - "$tmpdir" <<'PY'
from pathlib import Path
import csv, math, sys
tmp=Path(sys.argv[1])
for output in sorted(tmp.glob('*.csv')):
    with output.open() as live, Path(output.name).open() as orig:
        a,b=list(csv.reader(live)),list(csv.reader(orig))
    assert a[0]==b[0] and len(a)==len(b),output
    for lr,rr in zip(a[1:],b[1:]):
        assert len(lr)==len(rr)
        for x,y in zip(lr,rr):
            if x==y: continue
            try:
                ok=math.isclose(float(x),float(y),abs_tol=1e-9,rel_tol=1e-9)
            except ValueError:
                ok=False
            assert ok,(output.name,x,y)
assert (tmp/'T18.svg').stat().st_size>1000
print('Replayed',len(list(tmp.glob('*.csv'))),'tables and regenerated the figure.')
PY
