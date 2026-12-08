#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
sha256sum --quiet -c manifest.sha256
git clone -q -b forecast forecast.bundle "$scratch/forecast"
python3 - "$scratch/forecast" <<'PY'
import hashlib,json,subprocess,sys
from pathlib import Path
f=Path(sys.argv[1])
lock=json.loads(Path('locks.json').read_text())
assert subprocess.check_output(['git','-C',str(f),'rev-parse','HEAD'],text=True).strip()==lock['commit']
for file,digest in lock['files'].items():
    for root in (Path('.'),f):assert hashlib.sha256((root/file).read_bytes()).hexdigest()==digest
PY
python3 predict.py "$scratch/forecast.csv"
python3 measure.py "$scratch/observations.csv"
python3 check.py "$scratch"
python3 - "$scratch" <<'PY'
import csv,math,sys
from pathlib import Path
tmp=Path(sys.argv[1])
for name in ['forecast.csv','observations.csv','checks.csv']:
    def read(path):
        with path.open() as f:return list(csv.reader(f))
    a,b=read(Path(name)),read(tmp/name)
    assert len(a)==len(b) and a[0]==b[0]
    for u,v in zip(a,b):
        assert len(u)==len(v)
        for i,j in zip(u,v):
            if i!=j: assert math.isclose(float(i),float(j),abs_tol=5e-10,rel_tol=2e-10),(name,i,j)
assert (tmp/'figure.svg').read_bytes()==Path('figure.svg').read_bytes()
PY
python3 refinement.py "$scratch/refinement.csv"
python3 - "$scratch/refinement.csv" <<'PYREF'
import csv,sys,math
def rows(p):
    with open(p) as f:return list(csv.reader(f))
a,b=rows(sys.argv[1]),rows("refinement.csv")
assert len(a)==len(b) and a[0]==b[0]
for x,y in zip(a[1:],b[1:]):
    assert len(x)==len(y) and all(math.isclose(float(i),float(j),abs_tol=1e-9,rel_tol=1e-9) for i,j in zip(x,y))
PYREF
python3 formal/check.py
if command -v lean >/dev/null; then lean formal/Ledger.lean; else echo 'Optional Lean kernel replay unavailable'; fi
echo 'Verified frozen forecast, simulated instruments, scores and figure.'
