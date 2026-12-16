#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 refine.sha256 floor.sha256
lean Charge.lean |diff -u lean.log -
for f in guard sharpen portal score refine floor;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified charge ceilings, collider and spacelike bounds'
