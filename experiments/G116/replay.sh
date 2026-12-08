#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git init --bare -q "$tmp/original"
git -C "$tmp/original" bundle verify "$PWD/forecast.bundle" >/dev/null 2>&1
git -C "$tmp/original" fetch -q "$PWD/forecast.bundle" refs/heads/forecast:refs/heads/forecast
python3 - "$tmp/original" <<'PY'
import hashlib,json,subprocess,sys
from pathlib import Path
lock=json.loads(Path('locks.json').read_text())
def git(*args):
    return subprocess.check_output(['git','-C',sys.argv[1],*args])
tip=git('rev-parse','refs/heads/'+lock['branch']).decode().strip()
assert tip==lock['commit'], 'forecast tip differs from archived lock'
for name,digest in lock['files'].items():
    assert hashlib.sha256(git('show',tip+':'+name)).hexdigest()==digest, name
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest, name
PY
mkdir "$tmp/run"
if [[ -f bench.py ]]; then python3 bench.py "$tmp/run"; fi
python3 predict.py "$tmp/run"
python3 measure.py "$tmp/run"
python3 - "$tmp/run" <<'PY'
from pathlib import Path
import csv,math,sys
outputs=sorted(Path(sys.argv[1]).iterdir())
for path in outputs:
    reference=Path(path.name)
    if reference.read_bytes()==path.read_bytes():continue
    if path.suffix!='.csv':raise ValueError(path.name+' differs')
    def rows(p):
        with p.open(newline='') as f:return list(csv.reader(f))
    a,b=rows(path),rows(reference)
    if len(a)!=len(b) or a[0]!=b[0]:raise ValueError(path.name+' rows or header differ')
    for n,(left,right) in enumerate(zip(a,b)):
        if len(left)!=len(right):raise ValueError((path.name,n))
        for x,y in zip(left,right):
            if x!=y and not math.isclose(float(x),float(y),rel_tol=2e-12,abs_tol=5e-12):
                raise ValueError((path.name,n,x,y))
print('Reproduced '+', '.join(file.name for file in outputs))
PY
python3 formal/check.py
if command -v lean >/dev/null; then lean formal/Ledger.lean; else echo 'Lean 4.19.0 absent from PATH; run the optional kernel replay once installed.'; fi
