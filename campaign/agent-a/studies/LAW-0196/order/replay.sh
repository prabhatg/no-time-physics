#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum -c freeze.sha256 extension.sha256 inputs.sha256 clocks.sha256
{ lean Flux.lean && lean Contour.lean; } |diff -u lean.log -
python ruler.py |diff -u ruler.log -
python echo.py
python guards.py |diff -u guards.log -
python verify.py |diff -u verify.log -
python fdr.py |diff -u fdr.log -
echo 'Checked all 24 transfer and noise tests and eight clock histories.'
