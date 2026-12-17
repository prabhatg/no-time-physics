#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256 bulk.sha256 pair.sha256
src="$PWD"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp audit.py checks.py bulk.py "$tmp"
cd "$tmp"
python -B audit.py > audit.log
python -B checks.py > checks.log
python -B bulk.py > bulk.log
for f in race.tsv spans.tsv audit.log checks.log bulk.log; do cmp "$src/$f" "$f"; done
echo 'Instrument checks reproduced.'
