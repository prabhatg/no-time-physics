#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bash replay.sh
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
PYTHONDONTWRITEBYTECODE=1 python3 convergence.py "$temp/convergence.csv"
python3 compare_csv.py convergence.csv "$temp/convergence.csv"
OPENBLAS_NUM_THREADS=1 python3 plot_refinement.py "$temp/refinement.svg"
cmp refinement.svg "$temp/refinement.svg"
