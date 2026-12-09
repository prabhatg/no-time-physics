#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 event.py forecast
python3 event.py score
python3 checks.py
python3 algebra.py > formal-results.txt
