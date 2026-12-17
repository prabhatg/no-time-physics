#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256 horizon.sha256
python source.py | diff -u source.log -
python - <<'PY'
import math,pathlib,sys,subprocess
for name in ['test','horizon']:
    out=subprocess.check_output([sys.executable,name+'.py'],text=True)
    old=pathlib.Path(name+'.log').read_text()
    for x,y in zip(old.splitlines(),out.splitlines(),strict=True):
        if x==y:continue
        if x.startswith('screens'):raise ValueError(y)
        if x.split()[0] in ('kick','flat','dust','photon','noVac'):
            assert x.split()[-3:]==y.split()[-3:]
        for a,b in zip(x.split(),y.split(),strict=True):
            if a==b:continue
            assert math.isclose(float(a),float(b),rel_tol=2e-5,abs_tol=1e-12 if abs(float(a))>=1e-12 or x.startswith('flat') else 0.),(name,a,b)
    print('Verified gravity',name)
PY
if [[ "${1:-}" != '--skip-lean' ]];then
 : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean Source.lean |diff -u Source.log -
fi
test "$(grep -c 'depends on axioms' Source.log)" -eq 4
if grep -E 'sorryAx|error:|warning:' Source.log;then exit 1; fi
