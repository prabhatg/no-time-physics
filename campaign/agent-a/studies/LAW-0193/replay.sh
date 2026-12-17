#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c MANIFEST.sha256
sha256sum -c freeze.sha256 refine.sha256 electric.sha256
lean Shell.lean|diff -u Shell.log -
python guards.py|diff -u guards.log -
python meter.py|diff -u meter.log -
python bounds.py|diff -u bounds.csv -
python bounds.py --tight|diff -u tight.csv -
python verify.py|diff -u verify.log -
python verify.py tight.csv --tight|diff -u tight.log -
python ledger.py|diff -u ledger.log -
python plot.py|diff -u figure.svg -
cat tight.log
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
jobs=()
parts=(rival ward recoil order response spin circuit)
for m in "${parts[@]}"; do
  bash "$m/replay.sh" >"$d/$m" 2>&1 &
  jobs+=("$!")
done
status=0
for p in "${jobs[@]}";do wait "$p" || status=1;done
for m in "${parts[@]}";do echo "Checking $m";cat "$d/$m"; done
test "$status" = 0
sha256sum --quiet -c MANIFEST.sha256
echo "Verified LAW-0193"
