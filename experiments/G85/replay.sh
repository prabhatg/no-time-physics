#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
sha256sum -c --quiet manifest.sha256
sha256sum -c --quiet frozen.sha256
sha256sum -c --quiet encounter_frozen.sha256
python run.py > run.log
python encounter.py
python figure.py
sha256sum -c --quiet manifest.sha256
