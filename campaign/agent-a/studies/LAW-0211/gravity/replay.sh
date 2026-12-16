#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.. OPENBLAS_NUM_THREADS=1
sed 's,../../LAW-0210/,../,g' freeze.sha256 |sha256sum --quiet -c -
sha256sum --quiet -c extension.sha256 dual.sha256
lean Density.lean | diff -u lean.log -
for f in checks rates finite trial ceiling budget uniform dual cross; do python "$f.py"|diff -u "$f.log" -; done
echo 'Verified filter-independent crossing and causal separation, finite-band bounds and dual moment certificates'
