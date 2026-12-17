#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python checks.py | diff -u checks.log -
python - <<'PY'
from pathlib import Path
import subprocess,sys,math
for n in ['trial','matching']:
    result=subprocess.check_output([sys.executable,n+'.py'],text=True)
    for row,new in zip(Path(n+'.log').read_text().splitlines(),result.splitlines(),strict=True):
        if row==new:continue
        assert not row.startswith('first')
        for a,b in zip(row.split(),new.split(),strict=True):
            if a!=b:
                assert not a.isdigit() and math.isclose(float(a),float(b),rel_tol=1e-6,abs_tol=1e-12),(row,new)
    print('Verified free trial',n)
PY
if [[ "${1:-}" != '--skip-lean' ]];then
 : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean Free.lean |diff -u Free.log -
fi
test "$(grep -c 'depends on axioms' Free.log)" -eq 5
if grep -E 'sorryAx|error:|warning:' Free.log;then exit 1; fi
