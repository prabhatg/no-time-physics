#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 tail.sha256 adjust.sha256
python checks.py |diff -u checks.log -
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j2 Ripple.lean |diff -u Ripple.log -
fi
test "$(grep -c axioms Ripple.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Ripple.log; then exit 1;fi
python - <<'PY'
import subprocess,sys,math
from pathlib import Path
for name in ('ripple','tail'):
    result=subprocess.check_output([sys.executable,name+'.py'],text=True)
    for line,expected in zip(result.splitlines(),Path(name+'.log').read_text().splitlines(),strict=True):
        for a,b in zip(line.split(),expected.split(),strict=True):
            if a!=b:assert math.isclose(float(a),float(b),rel_tol=2e-5,abs_tol=5e-9),(line,expected)
PY
echo 'Verified thermal anchor and phase perturbation challenge'
