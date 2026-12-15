#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
sha256sum -c freeze.sha256 electric.sha256 refresh.sha256
python -B check_ring.py |diff -u check_ring.log -
python -B wilson.py |diff -u check.log -
python -B magnetic.py |diff -u magnetic.log -
mkdir -p "$out/old" "$out/new"
bash initial.sh "$out/old" |diff -u initial.log -
python -B ring_score.py "$out/old" initial |diff -u initial-scores.log -
bash rings.sh "$out/new" |diff -u rings.log -
python -B ring_score.py "$out/new" |diff -u electric.log -
bash generate.sh "$out" |diff -u generated.log -
bash solve.sh "$out" |diff -u solved.log -
python -B score.py "$out" |diff -u slab.log -
echo "Widths replay passed"
