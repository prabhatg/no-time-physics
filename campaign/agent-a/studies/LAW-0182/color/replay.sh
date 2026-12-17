#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
sha256sum -c finite.sha256 hop.sha256
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
lean Bound.lean
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 color.py > "$out"
diff -u color.log "$out"
cat "$out"
python3 finite.py > "$out"
diff -u finite.log "$out"
cat "$out"
