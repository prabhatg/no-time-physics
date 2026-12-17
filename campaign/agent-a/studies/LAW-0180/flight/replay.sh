#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c freeze.sha256 static.sha256
python -B measure.py "$tmp" > "$tmp/study.log"
python -B energy.py > "$tmp/energy.log"
for f in returns.tsv ranging.tsv study.log energy.log; do cmp "$tmp/$f" "$f"; done
echo 'Peierls packet clock, flight and static probes replayed'
