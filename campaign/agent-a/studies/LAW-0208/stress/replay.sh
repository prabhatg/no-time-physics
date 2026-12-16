#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c refinement.sha256
lean Mixing.lean|diff -u lean.log -
for name in algebra refined wave direct ripple; do
 target="$name"; if test "$name" = refined; then target=setup; fi
 python "$name.py" | diff -u "$target.log" -
done
sha256sum --quiet -c pos.sha256
lean Mass.lean|diff -u mass.log -
python posformal.py|diff -u posformal.log -
python positronium.py|diff -u positronium.log -
echo 'Verified screened continuum kinetic and mass insertions, saturated contact and warped metric responses'
