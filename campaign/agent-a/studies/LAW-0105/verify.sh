#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c MANIFEST.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.sh *.py *.md *.lean *.smt2 *.sha256 *.json distribution.csv environment.txt "$tmp/"
cd "$tmp"
bash core.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python inverse.py > inverse.log
bash finish.sh
sha256sum -c MANIFEST.sha256
