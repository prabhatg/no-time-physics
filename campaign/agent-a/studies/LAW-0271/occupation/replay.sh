#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 extension.sha256
python -B shell.py | diff -u shell.log -
echo 'Finite L shell, current bounds, resolution and energy passed'
