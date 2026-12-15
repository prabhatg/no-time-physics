#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH TERMS POINTS
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c fit.sha256
lean Speed.lean |diff -u lean.log -
python certify.py |diff -u proof.log -
python low.py |diff -u low.log -
python envelope.py |diff -u envelope.log -
python poles.py |diff -u poles.log -
echo 'Verified K8 counterexamples, K16 cone, front constants and failed transfer'
