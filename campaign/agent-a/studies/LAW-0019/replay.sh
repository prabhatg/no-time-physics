#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
python3 split_source.py
python3 predict.py
sha256sum -c frozen.sha256
python3 evaluate_field_up.py --table source/table2.csv --out up-evaluation.json
python3 figure.py
