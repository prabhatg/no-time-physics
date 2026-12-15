#!/bin/bash
# Optional long search. Acceptance depends on exact verification, not iteration counts.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
python dr.py "$d" 68 440 .995
python dual.py "$d" 1024,67,850
python improve.py "$d/dual1024_67.json" .01 "$d/dual-final.json"
python verify.py "$d/case1024_68.json" "$d/dual-final.json"
