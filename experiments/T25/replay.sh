#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c protocol.sha256 lock.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python forecast.py --out "$tmp"
python run.py --lock "$tmp" --out "$tmp"
python - "$tmp" <<'PY'
import csv,math,sys
from pathlib import Path
for name in ('calibration.csv','forecast.csv','fields.csv','density.csv','extrapolation.csv','slopes.csv','checks.csv'):
    with Path(name).open() as a,(Path(sys.argv[1])/name).open() as b:
        first,second=list(csv.reader(a)),list(csv.reader(b))
    assert len(first)==len(second) and first[0]==second[0],name
    for x,y in zip(first[1:],second[1:]):
        assert len(x)==len(y),name
        for i,(v,w) in enumerate(zip(x,y)):
            if v != w:
                assert math.isclose(float(v),float(w),rel_tol=1e-9,abs_tol=1e-10),(name,i,v,w)
assert (Path(sys.argv[1])/'T25_scattering.svg').stat().st_size>1000
print("All reference tables reproduced.")
PY
python formal/exact_witness.py
if [[ ${1-} == --formal ]]; then
    (cd formal && lean WeakClock.lean && python3 check.py)
fi
