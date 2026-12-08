#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python - <<'PY'
import hashlib,json
from pathlib import Path
for lock in json.loads(Path("locks.json").read_text()).values():
    for name,want in lock["sha256"].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==want,name
PY
python predict.py --out "$d"
python run.py --reference "$d" --out "$d"
python axis_units.py --out "$d"
python - "$d" <<'PY'
import csv, math, sys
from pathlib import Path
d=Path(sys.argv[1])
for p in sorted(d.glob("*.csv")):
    with p.open() as a, Path(p.name).open() as b:
        actual,saved=list(csv.reader(a)),list(csv.reader(b))
    assert len(actual)==len(saved) and actual[0]==saved[0],p
    for x,y in zip(actual[1:],saved[1:]):
        assert len(x)==len(y)
        for k,v,w in zip(actual[0],x,y):
            if v!=w:
                assert k!="pass" and math.isclose(float(v),float(w),rel_tol=1e-12,abs_tol=2e-12),(p,k,v,w)
with (d/"checks.csv").open() as f: assert all(r["pass"]=="1" for r in csv.DictReader(f))
assert (d/"figure.svg").stat().st_size>1000
PY
