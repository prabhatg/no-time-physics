#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 diagonal.sha256
lean Positive.lean | diff -u Positive.log -
for script in check algebra diagonal;do
  python -B "$script.py" |diff -u "$script.log" -
done
echo 'Verified Wilson transfer, electric sectors and tilted-slice challenge'
