#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256
python3 theorem.py | diff -u theorem.log -
python3 simulate.py --export | diff -u simulate.log -
for f in paths*.csv.xz; do xz -dc "$f" | cmp - "${f%.xz}"; done
echo 'feedback replay matches'
