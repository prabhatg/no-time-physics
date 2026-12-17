#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 plateau.sha256 tick.sha256
python - <<'PY'
from pathlib import Path
import math, sys, subprocess
got=subprocess.check_output([sys.executable,'audit.py'],text=True)
for a,b in zip(got.splitlines(),Path('audit.log').read_text().splitlines(),strict=True):
    if a==b:continue
    for x,y in zip(a.split(),b.split(),strict=True):
        if x==y:continue
        assert not y.isdigit()
        assert math.isclose(float(x),float(y),rel_tol=1e-6,abs_tol=1e-12),(x,y)
PY
if [[ "${1:-}" != '--skip-lean' ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean Clock.lean | diff -u Clock.log -
fi
test "$(grep -c axioms Clock.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Clock.log;then exit 1;fi
echo 'Verified random-demand history clocks, energy certificates and tick precision'
