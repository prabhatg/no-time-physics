#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 run.py meters
python3 run.py forecast
python3 run.py score
python3 algebra.py > algebra-result.txt
python3 pions.py
python3 plot.py
python3 primary_audit.py
