#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
python audit.py | python -c '
import math,sys
for a,b in zip(open("audit.log"),sys.stdin,strict=True):
    if a.startswith("DOP853 "):
        assert b.startswith("DOP853 ") and math.isclose(float(a.split()[1]),float(b.split()[1]),rel_tol=2e-6)
    else:
        assert a==b,(a,b)'
if [[ "${1:-}" != "--skip-lean" ]]; then
  : "${MATHLIB_ROOT:?supply initialized Mathlib v4.19.0}"
  export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
  lean -j2 Linear.lean |diff -u Linear.log -
fi
test "$(grep -c 'axioms' Linear.log)" -eq 8
if grep -E 'sorryAx|error:|warning:' Linear.log;then exit 1;fi
echo 'Verified linear onset and control series'
