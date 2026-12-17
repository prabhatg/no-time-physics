#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
python - <<'PY'
import math,pathlib,subprocess,sys
out=subprocess.check_output([sys.executable,'late.py'],text=True).splitlines()
for line,reference in zip(out,pathlib.Path('late.log').read_text().splitlines(),strict=True):
    if line==reference:continue
    for x,y in zip(line.split(),reference.split(),strict=True):
        if x!=y:
            assert math.isclose(float(x),float(y),rel_tol=1.e-8,abs_tol=1.e-9 if line.startswith('control') else 0.),(line,reference)
PY
if [[ "${1:-}" != "--skip-lean" ]];then
 : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Late.lean | diff -u Late.log -
fi
test "$(grep -c axioms Late.log)" -eq 6
if grep -E 'sorryAx|error:|warning:' Late.log;then exit 1;fi
echo "Verified late Jordan trace bound, normalized budgets and entropy controls"
