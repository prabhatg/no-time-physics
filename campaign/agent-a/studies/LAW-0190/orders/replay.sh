#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c compression.sha256
w=$(mktemp -d)
trap 'rm -rf -- "$w"' EXIT
root=$PWD
(cd "$w";python "$root/compression.py" >compression.log)
python compressed.py "$w"
bash primary.sh
