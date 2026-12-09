#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 engine.py freeze
python3 engine.py observe
python3 score.py
python3 closure/check.py freeze
python3 closure/check.py observe
