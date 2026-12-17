#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256 addendum.sha256
lean Flow.lean |diff -u Flow.log -
for name in bulk guards; do
    python -B "$name.py" |diff -u "$name.log" -
done
echo "Bulk replay passed"
