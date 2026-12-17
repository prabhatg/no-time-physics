#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c design.sha256 extension.sha256
python - <<'PY'
import subprocess,sys,math,pathlib
old=pathlib.Path('pair.log').read_text().splitlines()
new=subprocess.check_output([sys.executable,'pair.py'],text=True).splitlines()
assert len(old)==len(new) and old[:6]==new[:6]
for a,b in zip(old,new,strict=True):
    if a==b: continue
    for x,y in zip(a.split(),b.split(),strict=True):
        if x!=y:
            assert not x.lstrip('-').isdigit()
            assert math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=0),(a,b)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Pair.lean|diff -u Pair.log -
fi
test "$(grep -c 'depends on axioms' Pair.log)" -eq 7
if grep -E 'sorryAx|error:|warning:' Pair.log;then exit 1;fi
echo 'Verified pair oscillator, calibrated chain, stress and anharmonic rivals'
