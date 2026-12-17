#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 adversary.sha256
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python checks.py | diff -u checks.log -
python - <<'PY'
import sys, math, subprocess, pathlib
for module in ['history','adversary']:
    run=subprocess.check_output([sys.executable,module+'.py'],text=True).splitlines()
    saved=pathlib.Path(module+'.log').read_text().splitlines()
    assert len(run)==len(saved)
    for a,b in zip(run,saved):
        for x,y in zip(a.split(),b.split(),strict=True):
            if x!=y:assert math.isclose(float(x),float(y),rel_tol=1e-5,abs_tol=1e-12),(module,x,y)
    print('dark verified',module)
PY
if [[ "${1:-}" != '--skip-lean' ]]; then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Dark.lean | diff -u Dark.log -
 echo 'Verified five dark matter implications'
fi
test "$(grep -c axioms Dark.log)" -eq 5
if grep -E 'sorryAx|error:|warning:' Dark.log; then exit 1; fi
