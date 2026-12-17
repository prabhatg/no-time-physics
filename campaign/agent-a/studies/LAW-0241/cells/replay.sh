#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 cap.sha256
python cap.py | diff -u cap.log -
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python - <<'PY'
from pathlib import Path
import math,subprocess,sys
x=Path("test.log").read_text().splitlines()
y=subprocess.check_output([sys.executable,'test.py'],text=True).splitlines()
for l,r in zip(x,y,strict=True):
    if l==r:continue
    for a,b in zip(l.split(),r.split(),strict=True):
        if a==b:continue
        assert math.isclose(float(a),float(b),rel_tol=1e-6,abs_tol=0 if l.startswith('DM ') else 1e-11),(l,r)
print("Verified scalaron radar, gate counts and rivals")
PY
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j2 Cell.lean | diff -u Cell.log -
  echo "Verified six cell implications"
fi
test "$(grep -c 'axioms' Cell.log)" -eq 6
if grep -E 'sorryAx|warning:|error:' Cell.log; then exit 1;fi
