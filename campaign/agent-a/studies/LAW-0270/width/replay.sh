#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 feedback.sha256
for x in channels relic; do python -B "$x.py"|diff -u "$x.log" -; done
echo 'Radial decay, feedback caps and doublet stress passed'
