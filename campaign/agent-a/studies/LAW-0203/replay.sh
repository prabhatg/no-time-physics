#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c MANIFEST.sha256
python ledger.py|diff -u ledger.log -
lean Checks.lean|diff -u lean.log -
sha256sum --quiet -c freeze.sha256
python curvature.py|diff -u curvature.log -
python plot.py|diff -u figure.svg -
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(memory mesh recoil crossed mirror order stress rival)
for m in "${parts[@]}"; do
  bash "$m/replay.sh" >"$d/$m" 2>&1 &
  jobs+=("$!")
done
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}";do echo "Checking $m";cat "$d/$m"; done
test "$status" = 0
sha256sum --quiet -c MANIFEST.sha256
echo "Verified LAW-0203"
