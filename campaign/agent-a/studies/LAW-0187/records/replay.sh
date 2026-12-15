#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256
lean Battery.lean | diff -u Battery.log -
for f in gates toy report scan; do
  python -B "$f.py" | diff -u "$f.log" -
done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in sea repeat; do
  python -B "$f.py" > "$tmp/$f"
  python -B compare.py "$f.dat" "$tmp/$f"
done
echo 'Verified dipole, energy-shell, twist and erasure audit'
