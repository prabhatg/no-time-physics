#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 stable.sha256 subtraction.sha256 gradient.sha256
lean Shift.lean|diff -u Shift.log -
python guards.py|diff -u guards.log -
for name in test subtraction gradient;do
  python "$name.py" >"$w/$name"
  python compare.py "$name.log" "$w/$name"
done
echo "Verified lapse, phase and curvature controls"
