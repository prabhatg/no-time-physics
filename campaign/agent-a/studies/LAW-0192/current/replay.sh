#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256 extra.sha256
w=$(mktemp -d);trap 'rm -rf -- "$w"' EXIT
python check.py >"$w/csv"
diff -u levels.csv "$w/csv"
python solve.py "$w/new.gz" > "$w/search"
diff -u search.log "$w/search"
python check.py "$w/new.gz" > "$w/new"
python - "$w/new" <<'PY'
import csv,sys
a,b=[list(csv.reader(open(n))) for n in ('levels.csv',sys.argv[1])]
assert a[0]==b[0] and len(a)==len(b)==97
for x,y in zip(a[1:],b[1:]):
    assert x[:4]==y[:4] and all(abs(float(i)-float(j))<1e-6 for i,j in zip(x[4:],y[4:]))
print('96 exact finite comparisons and fresh search passed')
PY
