#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 bandwidth.sha256
lean Thermal.lean | diff -u Thermal.log -
python -B tests.py | diff -u tests.log -
python -B drift.py | diff -u drift.log -
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for s in sweep refine; do
  python -B "$s.py" > "$tmp/$s"
  python -B compare.py "$s.log" "$tmp/$s"
done
echo 'Verified compact thermal and interferometer challenge'
