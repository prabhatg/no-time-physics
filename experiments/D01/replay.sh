#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
sha256sum --check --quiet frozen.sha256
python run.py
python independent.py
python figure.py
if [ "${1:-}" != --numeric ]; then sha256sum --check --quiet manifest.sha256; fi
