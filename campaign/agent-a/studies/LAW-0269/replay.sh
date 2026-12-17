#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONPATH PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
bash verify.sh "$@"
bash work/replay.sh
bash figure.sh
sha256sum --quiet -c MANIFEST.sha256
echo "LAW-0269 replay passed ${1:-including Lean}"
