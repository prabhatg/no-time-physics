#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python partner.py >"$tmp"
diff -u partner.log "$tmp"
echo "Supersymmetric partner tests passed"
