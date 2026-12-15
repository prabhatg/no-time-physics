#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum -c freeze.sha256 extension.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lean Work.lean
python algebra.py
python propose.py > "$tmp/roots.csv"
cmp roots.csv "$tmp/roots.csv"
python verify.py > "$tmp/readings.csv"
cmp readings.csv "$tmp/readings.csv"
python lift.py
python summary.py > "$tmp/summary.log"
cmp summary.log "$tmp/summary.log"
echo 'Verified work, recoil, escaping thresholds and trial bounds'
