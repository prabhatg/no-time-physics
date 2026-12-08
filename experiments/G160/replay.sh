#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python3 run.py
python3 calibrate.py
python3 formal/check.py
if command -v lean >/dev/null 2>&1; then lean formal/Offset.lean; fi
