#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 extra.sha256
for m in quartic compare; do python "$m.py" |diff -u "$m.log" -;done
echo 'Verified quartic radiation action, same-load probes and numerical sign brackets'
