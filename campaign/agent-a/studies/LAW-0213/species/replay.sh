#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 split.sha256 magnetic.sha256 order.sha256
python scan.py | diff -u scan.csv -
for name in single magnetic bounds sweep order verify; do
  python "$name.py" | diff -u "$name.log" -
done
echo 'Species replay passed'
