#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256 tag.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -B counter.py > "$tmp/counter.log"
python -B experiment.py "$tmp" > "$tmp/experiment.log"
python -B tag.py "$tmp/tag.tsv" > "$tmp/tag.log"
for f in tag.tsv tag.log experiment.log counter.log clock.tsv distance.tsv; do cmp "$f" "$tmp/$f"; done
echo 'Internal modes and static work audit reproduced'
