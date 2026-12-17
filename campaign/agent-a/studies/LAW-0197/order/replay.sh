#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 extension.sha256 station.sha256 common-gains.sha256 ticks.sha256 pair.sha256 inputs.sha256
{ lean Closure.lean && lean Flux.lean && lean Contour.lean; } |diff -u lean.log -
python ruler.py |diff -u ruler.log -
python echo.py
python ticks.py |diff -u ticks.log -
python guards.py |diff -u guards.log -
python pair.py |diff -u pair.log -
python verify.py |diff -u verify.log -
grep 'indices' verify.log |sed 's/.*indices //' | diff -u columns -
python fdr.py |diff -u thermal.log -
echo 'Verified signed flux, output metrics, Wick and thermal defects, and triggered echoes.'
