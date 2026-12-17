#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum --quiet -c design.sha256 stress.sha256
python -B cold.py | diff -u cold.log -
echo 'Cold eigenpole, charge and angular tadpole checks passed'
