#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
python - <<'PY'
from pathlib import Path
import hashlib, json
for name, expected in json.loads(Path("locks.json").read_text())["sha256"].items():
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==expected, name
PY
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python predict.py --out "$out"
python observe.py --out "$out" --reference "$out"
python - "$out" <<'PY'
from pathlib import Path
import csv, math, sys
for name in ("forecast.csv","forecast_maps.csv","observations.csv","spin_tomography.csv",
             "joint_density.csv","equal_map_witness.csv","checks.csv"):
    def read(path):
        with path.open() as source:
            return list(csv.reader(source))
    expected, actual=read(Path(name)),read(Path(sys.argv[1])/name)
    assert len(expected)==len(actual),name
    for old,new in zip(expected,actual):
        assert len(old)==len(new),name
        for x,y in zip(old,new):
            if x!=y:
                assert math.isclose(float(x),float(y),rel_tol=1e-11,abs_tol=1e-11),(name,x,y)
import xml.etree.ElementTree as ET
for path in (Path("figure.svg"),Path(sys.argv[1])/"figure.svg"):
    assert ET.parse(path).getroot().tag.endswith("svg"),path
    assert path.stat().st_size>1000,path
PY
