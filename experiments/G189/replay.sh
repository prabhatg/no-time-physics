#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
python3 calibration_fixture.py
python3 core.py predict
python3 core.py held
python3 validate.py
python3 refine_extra.py
