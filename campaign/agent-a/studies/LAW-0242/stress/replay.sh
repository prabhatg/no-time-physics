#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c design.sha256 rival.sha256 moment.sha256
python - <<'PY'
import subprocess,sys,math,pathlib
old=pathlib.Path('rod.log').read_text().splitlines()
new=subprocess.check_output([sys.executable,'rod.py'],text=True).splitlines()
assert len(old)==len(new) and old[:12]==new[:12] and old[-1]==new[-1]
for j,(a,b) in enumerate(zip(old,new)):
    if a==b:continue
    for x,y in zip(a.split(),b.split(),strict=True):
        if x!=y: assert math.isclose(float(x),float(y),rel_tol=1e-7,abs_tol=1.e-12 if j<20 else 0.),(x,y)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Stress.lean|diff -u Stress.log -
fi
test "$(grep -c 'depends on axioms' Stress.log)" -eq 5
if grep -E 'sorryAx|error:|warning:' Stress.log;then exit 1;fi
echo 'Verified elastic stress, coordinate comparison, calibration rivals and emission limits'
