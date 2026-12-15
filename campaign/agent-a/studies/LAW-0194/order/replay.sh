#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
sha256sum -c freeze.sha256 extension.sha256 causality.sha256
lean Support.lean | diff -u Support.log -
python guards.py | diff -u guards.log -
python probe.py >"$w/trial.csv" &
job=$!
python build.py >"$w/data.json"
cmp witness.json "$w/data.json"
python verify.py |diff -u verify.log -
python causality.py |diff -u causality.log -
wait "$job"
python compare.py "$w/trial.csv" |diff -u compare.log -
echo 'Verified order witnesses, causal test, spectral guard and numerical controls'
