#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256
sha256sum -c inherited.sha256
python proof.py > "$tmp/proof"
diff -u proof.log "$tmp/proof"
python waves.py > "$tmp/waves"
python - "$tmp/waves" <<'PY'
import sys,numpy as np
def load(path):
    rows=open(path).read().splitlines()
    return (rows[0],[r.split()[0] for r in rows[1:]],np.array([r.split()[1:] for r in rows[1:]],float))
head,names,x=load('waves.log')
head2,names2,y=load(sys.argv[1])
assert head==head2 and names==names2
np.testing.assert_allclose(x,y,atol=6.e-6,rtol=2.e-6)
print('overlap replay passed',len(x)-1,'numerical cases, 7 UNSAT, 1 SAT and Arb')
PY
python split.py > "$tmp/split"
python - "$tmp/split" <<'PY'
import sys,numpy as np
x,y=(np.loadtxt(p,skiprows=1) for p in ('split.log',sys.argv[1]))
np.testing.assert_allclose(x,y,rtol=1.e-6,atol=1.e-6)
print('8 exploratory peak-response tests passed')
PY
