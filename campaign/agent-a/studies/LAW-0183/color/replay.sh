#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256
lean Mix.lean | diff -u Mix.log -
for name in color guards; do
  python3 -B "${name}.py" | diff -u "${name}.log" -
done
echo "Verified LAW-0183 color"
