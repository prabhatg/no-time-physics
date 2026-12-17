#!/usr/bin/env bash
set -eu -o pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 refine.sha256
for f in center series alias;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified central lapse inversion, clock and rod resolution, dilute identification and matched rivals'
