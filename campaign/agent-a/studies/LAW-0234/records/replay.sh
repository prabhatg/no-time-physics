#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 added.sha256 volume.sha256
for s in aperture phase volume; do python "$s.py" | diff -u "$s.log" -;done
echo 'Verified L light aperture, spatial design, radiation phase, flux and two-leaf volume ambiguity'
