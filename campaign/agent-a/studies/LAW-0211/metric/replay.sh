#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 derivative.sha256
lean Metric.lean | diff -u lean.log -
for f in guard stress derivative; do python "$f.py" | diff -u "$f.log" -; done
echo 'Verified common metric improvement, composition and high-transfer tests'
