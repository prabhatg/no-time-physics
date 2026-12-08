#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c protocol.sha256 lock.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python predict.py --out "$tmp"
python run.py --lock "$tmp" --out "$tmp"
python - "$tmp" <<'PY'
import csv,math,sys
from pathlib import Path
for name in ('bench','calibration','forecast','events','detectors','checks','schedules','layer_norms'):
    with Path(name+'.csv').open() as a,(Path(sys.argv[1])/(name+'.csv')).open() as b:
        saved,fresh=list(csv.reader(a)),list(csv.reader(b))
    assert saved[0]==fresh[0] and len(saved)==len(fresh),name
    for x,y in zip(saved[1:],fresh[1:]):
        assert len(x)==len(y)
        for i,(v,w) in enumerate(zip(x,y)):
            if v!=w:
                assert math.isclose(float(v),float(w),abs_tol=1e-11,rel_tol=1e-9),(name,i,v,w)
assert (Path(sys.argv[1])/'T28_local_clock.svg').stat().st_size>1000
print('Forecast, scheduling trace and all detector tables reproduced.')
PY
