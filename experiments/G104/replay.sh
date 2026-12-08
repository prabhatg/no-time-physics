#!/usr/bin/env bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
python - <<'PY'
import hashlib,json
from pathlib import Path
for group in json.loads(Path("locks.json").read_bytes()).values():
    for name,digest in group.items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest,name
PY
python calibrate.py --inputs "$here" --out "$d"
python predict.py --inputs "$here" --caldir "$d" --out "$d"
python run.py --inputs "$here" --forecasts "$d" --out "$d"
python plot.py --folder "$d"
python - "$d" <<'PY'
import csv, math, sys
from pathlib import Path
d=Path(sys.argv[1])
for name in ("calibration","fit","forecast","pair_forecast","raw_timestamps","observations","pair_observations","checks"):
    name+=".csv"
    with (d/name).open() as a,Path(name).open() as b:
        new=list(csv.reader(a)); old=list(csv.reader(b))
    assert new[0]==old[0] and len(new)==len(old),name
    for u,v in zip(new[1:],old[1:]):
        assert len(u)==len(v),name
        for col,x,y in zip(new[0],u,v):
            if x!=y:
                assert col!="pass" and math.isclose(float(x),float(y),rel_tol=1e-12,abs_tol=2e-12),(name,col,x,y)
with (d/"checks.csv").open() as a:
    checks=list(csv.DictReader(a))
assert len(checks)==129 and all(r["pass"]=="true" for r in checks)
assert (d/"figure.svg").stat().st_size>10000
print(f"{len(checks)} checks passed; numerical files and figure rebuilt in fresh directory.")
PY
