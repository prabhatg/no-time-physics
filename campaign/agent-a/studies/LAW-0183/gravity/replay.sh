#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Defect.lean |diff -u Defect.log -
for f in response joint periodic tests; do python -B "$f.py" |diff -u "$f.log" -; done
echo 'Verified defect gravity and stacked vacuum challenge'
