#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B checks.py > "$tmp/checks.log"
python -B test.py "$tmp" > "$tmp/test.log"
for f in test.log checks.log moments.tsv phases.tsv spans.tsv; do cmp "$f" "$tmp/$f"; done
echo 'Mobile clock and parked material ruler checks passed'
