#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 lock.sha256
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
python predict.py --out "$tmp"
for name in calibration.csv forecast.csv lock.sha256; do cmp "$name" "$tmp/$name"; done
python run.py --lock "$tmp" --out "$tmp"
python - "$tmp" <<'PY'
import csv, math, sys
from pathlib import Path
temp=Path(sys.argv[1])
for name in ("readings.csv","density.csv","checks.csv"):
    with Path(name).open() as f, (temp/name).open() as g:
        reference=list(csv.reader(f))
        rerun=list(csv.reader(g))
    assert len(reference)==len(rerun) and reference[0]==rerun[0],name
    for a,b in zip(reference,rerun):
        assert len(a)==len(b),name
        for i,(x,y) in enumerate(zip(a,b)):
            if x!=y:
                assert math.isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-11),(name,i,x,y)
assert (temp/"T20_interference.svg").stat().st_size > 1000
print("Exact locks and numerical reference tables reproduced.")
PY
if [[ ${1-} == --formal ]]; then
    (cd formal && lean Interference.lean && python3 check.py)
fi
