#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
path=${1:-}
if [[ -z "$path" ]]; then
  path="$tmp/STAT+SYS.cov"
  curl -fLsS --retry 3 https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES_STAT%2BSYS.cov -o "$path"
fi
python pack.py "$path"
python direct.py "$path" | tee "$tmp/direct.out"
python compare.py direct.out "$tmp/direct.out"
