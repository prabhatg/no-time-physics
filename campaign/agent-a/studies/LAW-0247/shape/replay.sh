#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONPATH PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c freeze.sha256 witnesses.sha256
if [[ "${1:-}" != "--skip-lean" ]]; then
 : "${MATHLIB_ROOT:?supply built Mathlib v4.19.0}"
 export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean |tr ' ' ':')"
 lean -j2 Shape.lean |diff -u Shape.log -
fi
python check.py |diff -u check.log -
cd ..
python shape/certify.py |diff -u shape/certify.log -
python shape/bridge.py | diff -u shape/bridge.log -
python shape/score.py |python -c '
import sys,math
for a,b in zip(open("shape/score.log"),sys.stdin,strict=True):
    for i,(x,y) in enumerate(zip(a.split(),b.split(),strict=True)):
        if x==y:continue
        atol=2e-5 if "step scale" in a and i>=7 else 2e-12
        assert math.isclose(float(x),float(y),rel_tol=3e-6,abs_tol=atol),(a,b)'
echo 'Verified five monotone thermal attacks'
