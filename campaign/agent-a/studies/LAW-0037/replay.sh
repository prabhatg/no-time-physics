#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 --version
python3 -c 'import numpy;print("NumPy",numpy.__version__)'
python3 algebra.py
python3 simulate.py
python3 neutral.py
python3 audit.py
python3 solver.py
lean --version
lean Agreement.lean
python3 figure.py
sha256sum -c SHA256SUMS
