#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python audit.py | python -c '
import sys,math
for a,b in zip(open("audit.log"),sys.stdin,strict=True):
    for x,y in zip(a.split(),b.split(),strict=True):
        if x!=y:assert math.isclose(float(x),float(y),rel_tol=1e-6,abs_tol=2e-13),(a,b)'
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Regular.lean |diff -u Regular.log -
fi
test "$(grep -c 'axioms' Regular.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Regular.log;then exit 1;fi
echo 'Verified regular-boundary quadrature, finite momentum and smooth pulse controls'
