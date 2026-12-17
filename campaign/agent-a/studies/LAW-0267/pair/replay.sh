#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C
sha256sum --quiet -c *.sha256
for i in quench recoil width;do
    python -B "$i.py" |diff -u "$i.log" -
done
echo 'Partner occupation, recoil and decay checks passed'
