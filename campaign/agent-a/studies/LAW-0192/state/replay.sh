#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
sha256sum -c ports.sha256 signs.sha256 field.sha256
sha256sum -c cut.sha256
python cut.py | diff -u cut.log -
python cutcheck.py | diff -u cutcheck.log -
python project.py | diff -u project.log -
sha256sum -c minimal.sha256 rank.sha256
for m in minimal minimalcheck rank rankcheck; do python "$m.py" |diff -u "$m.log" -; done
python ledger.py|diff -u ledger.log -
python diamond.py|diff -u diamond.log -
python ports.py "$d/ports.csv" >"$d/ports.log"
diff -u ports.csv "$d/ports.csv"
diff -u <(sed 's/ max error.*//' ports.log) <(sed 's/ max error.*//' "$d/ports.log")
python audit.py "$d/ports.csv"|diff -u audit.log -
python signs.py "$d/ports.csv"|diff -u signs.log -
python field.py "$d/root.npy"
python fieldcheck.py "$d/root.npy"|diff -u field.log -
python full.py "$d/full.csv" >"$d/full.log"
python - "$d/full.csv" <<'PY'
import sys,csv,math
def rows(p):
    return list(csv.reader(open(p)))
a,b,c=map(rows,('full.csv',sys.argv[1],'anti.csv'))
assert len(a)==len(b)==len(c)==49 and a[0]==b[0]==c[0]
for i,j,k in zip(a[1:],b[1:],c[1:]):
    assert i[:4]==j[:4]==k[:4] and len(i)==len(j)==len(k)==9
    for m in range(4,9):
        assert math.isclose(float(i[m]),float(j[m]),abs_tol=2e-7,rel_tol=1e-6)
        assert math.isclose(float(i[m]),float(k[m])*(-1 if m==8 else 1),abs_tol=2e-7,rel_tol=1e-6)
    assert float(j[-1])>0
print('Verified neutral loop responses and numerical phase comparison')
PY
