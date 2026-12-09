#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python3 freeze.py
python3 matrix.py
python3 solver.py
lean --version
lean Audit.lean
