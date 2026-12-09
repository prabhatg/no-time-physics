#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python calibrate.py
python forecast.py
python apparatus.py
python score.py
python figure.py
