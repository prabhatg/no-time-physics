#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
sha256sum --quiet -c shell.sha256
lean Source.lean |diff -u lean.log -
python algebra.py |diff -u algebra.log -
(python pair.py support |diff -u support.log -) &
pid=$!
python sea.py |diff -u loops.log -
python pair.py |diff -u pair.log -
python rival.py |diff -u rival.log -
python shell.py |diff -u shell.log -
wait "$pid"
echo "Verified charge and pair response, spectator parity, support grid and source rival"
