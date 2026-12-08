#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
python - <<'PY'
import hashlib
from pathlib import Path
for row in Path("forecast.sha256").read_text().splitlines():
    digest,name=row.split()
    original=Path('original_display')/name
    p=original if original.exists() else Path(name)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,p
print("Original forecast snapshot verified")
PY
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
python forecast.py --out "$tmpdir"
python run.py --reference "$tmpdir" --out "$tmpdir"
python - "$tmpdir" <<'PY'
import math,csv,sys
from pathlib import Path
root=Path(sys.argv[1])
for dest in sorted(root.glob('*.csv')):
    with dest.open() as a, Path(dest.name).open() as b:
        aa,bb=list(csv.reader(a)),list(csv.reader(b))
    assert len(aa)==len(bb) and aa[0]==bb[0],dest.name
    for xrow,yrow in zip(aa[1:],bb[1:]):
        assert len(xrow)==len(yrow)
        for x,y in zip(xrow,yrow):
            if x==y: continue
            try: ok=math.isclose(float(x),float(y),abs_tol=1e-9,rel_tol=1e-9)
            except ValueError: ok=False
            assert ok,(dest.name,x,y)
def rows(p):
    with p.open() as f: return list(csv.DictReader(f))
original=rows(Path('original_display/predictions.csv')); current=rows(Path('predictions.csv'))
for old,new in zip(original,current):
    fields={k for k in old if old[k]!=new[k]}
    if old['route']=='blank' and old['port']=='R':
        assert fields=={'Q_A','Q_B'}
    else: assert not fields
for name,expected in [('predictions.csv',6),('benchmark_readings.csv',2)]:
    dark=[r for r in rows(root/name) if float(r['mass'])<1e-12]
    assert len(dark)==expected
    for r in dark:
        assert r['route']=='blank' and r['port']=='R'
        assert all(math.isnan(float(r[k])) for k in ('Q_A','Q_B','X_A','X_B','p_S','p_A','p_B','purity','eigen_1','eigen_2','eigen_3'))
assert (root/'T23.svg').stat().st_size>1000
print("Replayed",len(list(root.glob('*.csv'))),"tables, verified display correction and regenerated figure.")
PY
python3 history/recover.py
