#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 challenge.sha256 finite.sha256
lean Invariant.lean |diff -u lean.log -
python guard.py |diff -u guard.log -
python verify.py |diff -u scores.log -
python rivals.py |diff -u rivals.log -
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
sed '1s/[[:digit:]]*$/1000000000/' witness.txt >"$d/fake"
if python verify.py "$d/fake" >"$d/check" 2>&1;then exit 1;fi
grep -q 'AssertionError:' "$d/check"
echo 'Verified two-order theorem, 56 contact scores, 10 calibration challenges and rejected false forward equality'
