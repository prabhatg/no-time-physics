#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extension.sha256
python checks.py |diff -u checks.log -
python - <<'PY'
import subprocess,sys,pathlib,math
for name in ['geometry','profile']:
    lines=subprocess.check_output([sys.executable,name+'.py'],text=True).splitlines()
    for x,y in zip(lines,pathlib.Path(name+'.log').read_text().splitlines(),strict=True):
        for a,b in zip(x.split(),y.split(),strict=True):
            if a==b:continue
            assert math.isclose(float(a),float(b),rel_tol=2e-5,abs_tol=1e-8),(name,x,y)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
 lean -j2 Force.lean |diff -u Force.log -
fi
test "$(grep -c axioms Force.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Force.log;then exit 1;fi
echo 'Verified force calibration profiles, angular integrals and exposure controls'
