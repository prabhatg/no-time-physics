#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c design.sha256
python - <<'PY'
import math,subprocess,sys,pathlib
old=pathlib.Path('echo.log').read_text().splitlines()
new=subprocess.check_output([sys.executable,'echo.py'],text=True).splitlines()
assert len(new)==len(old)==9 and new[:4]==old[:4]
for a,b in zip(old[4:],new[4:]):
    assert len(a.split())==len(b.split())==7
    assert all(math.isclose(float(u),float(v),rel_tol=1e-6,abs_tol=1e-12) for u,v in zip(a.split(),b.split()))
print('Verified finite exchange echo, energy and timing bounds')
PY
