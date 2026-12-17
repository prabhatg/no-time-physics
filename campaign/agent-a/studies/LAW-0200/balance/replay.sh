#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
sha256sum -c freeze.sha256
lean Count.lean > "$d/lean"
diff -u lean.log "$d/lean"
python algebra.py > "$d/algebra"
diff -u algebra.log "$d/algebra"
python certify.py > "$d/new"
diff -u data.log "$d/new"
python verify.py
echo 'Verified centered determinant chirality, counting, speeds and geometry'
