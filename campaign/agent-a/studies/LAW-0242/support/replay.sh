#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extra.sha256 diamond.sha256
python diamond.py |diff -u diamond.log -
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python model.py |diff -u model.log -
python - <<'PY'
import subprocess,sys,math,pathlib
for l,r in zip(pathlib.Path('modes.log').read_text().splitlines(),subprocess.check_output([sys.executable,'modes.py'],text=True).splitlines(),strict=True):
    if l==r: continue
    for a,b in zip(l.split(),r.split(),strict=True):
        if a!=b: assert math.isclose(float(a),float(b),rel_tol=1.e-6),(l,r)
PY
echo "Verified elastic radar and tip inertia moments"
if [[ "${1:-}" != "--skip-lean" ]];then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean | tr ' ' ':')"
  lean -j2 Rod.lean | diff -u Rod.log -
  echo "Verified nine support and diamond implications"
fi
test "$(grep -c 'axioms' Rod.log)" -eq 9
if grep -E 'sorryAx|warning:|error:' Rod.log; then exit 1;fi
