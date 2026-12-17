#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 sharp.sha256 line.sha256
python - <<'PY'
import math,pathlib,subprocess,sys
for file in ('port','line'):
    old=pathlib.Path(file+'.log').read_text().splitlines()
    new=subprocess.check_output([sys.executable,file+'.py'],text=True).splitlines()
    for x,y in zip(old,new,strict=True):
        if x==y:continue
        for a,b in zip(x.split(),y.split(),strict=True):
            if a!=b:assert math.isclose(float(a),float(b),rel_tol=1e-6,abs_tol=0),(a,b)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Load.lean |diff -u Load.log -
fi
test "$(grep -c 'axioms' Load.log)" -eq 7
test "$(grep -hE ' unsat$' port.log line.log |wc -l)" -eq 6
test "$(grep -hE ' sat$' port.log line.log |wc -l)" -eq 3
echo "Verified thermal port, profiling and conditional line information"
