#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 addition.sha256
for f in tide pole;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified quartic radial Jacobian, constrained angular form and imaginary-frequency bracket'
