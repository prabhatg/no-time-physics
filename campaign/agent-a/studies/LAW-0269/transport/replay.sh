#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256
python -B recapture.py |diff -u recapture.log -
python -B -W error refine.py |diff -u refine.log - & q=$!
python -B -W error solve.py |diff -u solve.log -
wait "$q"
echo 'Conditional angular, radial and visible energy exchange passed'
