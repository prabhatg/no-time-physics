#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
sha256sum -c freeze.sha256
lean Spectral.lean > "$d/lean"
diff -u lean.log "$d/lean"
python check.py > "$d/new"
diff -u check.log "$d/new"
python poles.py > "$d/levels"
python - "$d/levels" <<'PY'
import sys
a=open('levels.log').read().splitlines()
b=open(sys.argv[1]).read().splitlines()
assert len(a)==len(b)
for i,j in zip(a,b):
    m,n=i.split(),j.split()
    assert len(m)==len(n) and m[0]==n[0]
    assert all(abs(float(x)-float(y))<1e-7 for x,y in zip(m[1:],n[1:]))
print('Recoil audit, Arb work and bounds, Z3, Lean and numerical spectrum OK')
PY
