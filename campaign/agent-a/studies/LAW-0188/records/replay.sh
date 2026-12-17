#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C PYTHONPATH=..
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 extension.sha256
lean Record.lean | diff -u Record.log -
for f in gates supply; do
  python -B "$f.py" | diff -u "$f.log" -
done
python -B apparatus.py | diff -u routes.dat -
for f in report verify; do
  python -B "$f.py" | diff -u "$f.log" -
done
echo 'Verified local interferometer and retained controls'
