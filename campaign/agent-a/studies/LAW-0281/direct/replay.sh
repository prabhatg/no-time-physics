#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256
if [[ ${1:-} != --skip-lean ]]; then bash ../proof.sh Shear |diff -u Shear.log -;fi
python root.py |diff -u root.log -
python - <<'PY'
from pathlib import Path
import subprocess,sys
old=Path('finite.log').read_text().splitlines()
new=subprocess.check_output([sys.executable,'finite.py'],text=True).splitlines()
assert old[0]==new[0]
for a,b in zip(old[1:],new[1:],strict=True):
    for x,y in zip(a.split(),b.split(),strict=True):
        assert abs(float(x)-float(y))<5e-7,(x,y)
print("Direct Dirac shear spectra and unique positive crossing passed")
PY
