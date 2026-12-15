#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extension.sha256 krylov.sha256
lean Dark.lean|diff -u Dark.log -
python guards.py witness.json|diff -u guards.log -
python probe.py "$w/probe.csv" &
job=$!
python build.py "$w/data.json"
cmp witness.json "$w/data.json"
python verify.py witness.json |diff -u verify.log -
wait "$job"
python compare.py "$w/probe.csv" |diff -u compare.log -
echo 'Verified order ranks and numerical mode controls'
