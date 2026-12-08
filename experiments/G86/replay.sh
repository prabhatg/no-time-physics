#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
for file in manifest.sha256 frozen.sha256 separation_frozen.sha256; do sha256sum -c --quiet "$file"; done
python run.py > run.log
python separation.py
python figure.py
sha256sum -c --quiet manifest.sha256
