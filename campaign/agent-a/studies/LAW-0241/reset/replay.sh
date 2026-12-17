#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 addition.sha256 cycle.sha256
python - <<'PY'
import sys,pathlib,subprocess,math
for t in ('audit','steady'):
    lines=subprocess.check_output([sys.executable,t+'.py'],text=True).splitlines()
    expected=pathlib.Path(t+'.log').read_text().splitlines()
    for a,b in zip(lines,expected,strict=True):
        if a==b:continue
        assert not b.endswith('sat')
        for x,y in zip(a.split(),b.split(),strict=True):
            if x!=y: assert not y.isdigit() and math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=0)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 for f in Reset Cycle;do lean -j2 "$f.lean" |diff -u "$f.log" -;done
fi
test "$(grep -h 'axioms' Cycle.log Reset.log|wc -l)" -eq 10
if grep -E 'sorryAx|error:|warning:' Cycle.log Reset.log;then exit 1;fi
echo "Verified coherent and classical cycles, pairwise attacks and reset costs"
