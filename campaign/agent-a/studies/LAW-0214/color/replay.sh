#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 rival.sha256
lean Mass.lean |diff -u mass.log -
for f in sector rival;do python "$f.py" |diff -u "$f.log" -;done
echo 'Verified constrained mirror line, precision, spectral rivals and color repacking'
