#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 fit.sha256
python checks.py |diff -u checks.log -
python - <<'PY'
import math,subprocess,sys,pathlib
for stem in ('heat','dual','fit','rival','sensitivity'):
    z=subprocess.check_output([sys.executable,stem+'.py'],text=True).splitlines()
    for s,t in zip(z,pathlib.Path(stem+'.log').read_text().splitlines(),strict=True):
        for a,b in zip(s.split(),t.split(),strict=True):
            if a==b:continue
            assert math.isclose(float(a),float(b),rel_tol=3e-5,abs_tol=1e-9),(stem,s,t)
    print('Verified thermal',stem)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Heat.lean | diff -u Heat.log -
fi
test "$(grep -c axioms Heat.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Heat.log;then exit 1;fi
