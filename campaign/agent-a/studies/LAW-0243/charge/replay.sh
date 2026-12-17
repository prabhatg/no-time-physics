#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extension.sha256 finite.sha256
python split.py | diff -u split.log -
python - <<'PY'
import sys,subprocess,pathlib,math
for name in ('probe','finite'):
    a=pathlib.Path(name+'.log').read_text().splitlines()
    b=subprocess.check_output([sys.executable,name+'.py'],text=True).splitlines()
    for p,q in zip(a,b,strict=True):
        if p==q:continue
        if p.endswith('sat'):raise ValueError(p)
        for x,y in zip(p.split(),q.split(),strict=True):
            if x!=y:assert math.isclose(float(x),float(y),rel_tol=2e-6), (x,y)
PY
if [[ "${1:-}" != "--skip-lean" ]]; then
    : "${MATHLIB_ROOT:?initialize Mathlib v4.19.0}"
    export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
    lean -j2 Current.lean | diff -u Current.log -
fi
test "$(grep -c 'depends on axioms' Current.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Current.log; then exit 1; fi
echo 'Verified phase holdout, transformed nuclear stress and charge controls'
