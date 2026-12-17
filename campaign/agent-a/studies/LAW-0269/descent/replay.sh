#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c design.sha256 extension.sha256
python -B descent.py | diff -u descent.log -
python -B check.py | diff -u check.log -
echo 'Separatrix scattering, timing closure and coherence checks passed'
