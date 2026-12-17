#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
pids=()
for k in bounds cascade check sources later;do
    (python -B "$k.py" >"$d/$k") &
    pids+=("$!")
done
for pid in "${pids[@]}"; do wait "$pid";done
diff -u bounds.log "$d/bounds"
python - "$d" <<'PY'
from pathlib import Path
import sys,numpy as np
for fn,actual in [('summary','cascade'),('sources','sources'),('check','check'),('later','later')]:
    for a,b in zip(Path(fn+'.log').read_text().splitlines(),(Path(sys.argv[1])/actual).read_text().splitlines(),strict=True):
        if a==b: continue
        n=3 if a.startswith('channel ') else 1
        assert a.split()[:n]==b.split()[:n]
        assert np.allclose(np.array(a.split()[n:],float),np.array(b.split()[n:],float),rtol=5e-6,atol=1e-11),(a,b)
print('Empty-sector transport, opacity-independent delay, source ledger and refinement passed')
PY
