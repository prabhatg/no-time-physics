#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python - <<'PY'
import hashlib,json
from pathlib import Path
for name,digest in json.loads(Path("locks.json").read_text())["sha256"].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
PY
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python predict.py --out "$d"
python observe.py --out "$d" --reference "$d"
python - "$d" <<'PY'
import csv,math,sys
from pathlib import Path
for name in ("forecast.csv","calibration.csv","observations.csv","ledger.csv","checks.csv"):
    def read(p):
        with p.open() as f: return list(csv.reader(f))
    expected, fresh=read(Path(name)),read(Path(sys.argv[1])/name)
    assert len(expected)==len(fresh), name
    for a,b in zip(expected,fresh):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            if x!=y: assert math.isclose(float(x),float(y),rel_tol=1e-11,abs_tol=1e-11),(name,x,y)
assert (Path(sys.argv[1])/"figure.svg").stat().st_size>1000
PY
