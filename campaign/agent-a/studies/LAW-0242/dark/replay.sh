#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 rival.sha256 threshold.sha256 cross.sha256
python checks.py | diff -u checks.log -
python - <<'PY'
from pathlib import Path
import math, sys, subprocess
for stem in ('release','matched','threshold','cross'):
    out=subprocess.check_output([sys.executable,stem+'.py'],text=True)
    for a,b in zip(out.splitlines(),Path(stem+'.log').read_text().splitlines(),strict=True):
        if a==b:continue
        for x,y in zip(a.split(),b.split(),strict=True):
            if x==y:continue
            assert math.isclose(float(x),float(y),rel_tol=2e-5,abs_tol=1e-14),(stem,x,y)
    print('Verified dark',stem)
PY
if [[ "${1:-}" != '--skip-lean' ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean Bag.lean | diff -u Bag.log -
fi
test "$(grep -c axioms Bag.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Bag.log;then exit 1;fi
echo 'Verified thermal matching and scalaron release tests'
