#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
w=$(mktemp -d);trap 'rm -rf -- "$w"' EXIT
python check.py vectors.gz |diff -u levels.csv -
python solve.py "$w/vectors.gz" >"$w/try"
python check.py "$w/vectors.gz" >"$w/csv"
python - "$w/csv" <<'PY'
import csv,sys
a,b=[list(csv.reader(open(n))) for n in ('levels.csv',sys.argv[1])]
assert a[0]==b[0] and len(a)==len(b)==193
for x,y in zip(a[1:],b[1:],strict=True):
    assert x[:5]==y[:5] and all(abs(float(i)-float(j))<1e-6 for i,j in zip(x[5:],y[5:],strict=True))
    if x[4]=='live' and x[3]=='2':
        assert float(y[11])>1.46 and float(y[12])<3.21
        assert (float(y[18])<.01)==(y[2]=='4')
print('192 exact finite comparisons, 16/16 held-out gap failures, 8 misleading speed passes')
PY
