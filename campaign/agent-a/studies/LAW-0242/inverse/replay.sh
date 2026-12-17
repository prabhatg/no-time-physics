#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256 threshold.sha256 fisher.sha256
python - <<'PY'
import subprocess,pathlib,sys,math
old=pathlib.Path('check.log').read_text().splitlines()
new=subprocess.check_output([sys.executable,'check.py'],text=True).splitlines()
for x,y in zip(old,new,strict=True):
    if x==y:continue
    assert x.startswith(('packet half-width','positive input number'))
    for a,b in zip(x.split(),y.split(),strict=True):
        if a!=b:assert math.isclose(float(a),float(b),rel_tol=1e-8,abs_tol=1e-11)
PY
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Inverse.lean|diff -u Inverse.log -
fi
test "$(grep -c 'axioms' Inverse.log)" -eq 7
if grep -E 'sorryAx|error:|warning:' Inverse.log; then exit 1; fi
echo 'Verified passive transfer, splitter and phase controls'
