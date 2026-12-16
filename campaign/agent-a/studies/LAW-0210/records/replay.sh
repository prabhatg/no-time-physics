#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256 pair.sha256 spin.sha256
for f in Clock Arm Decoherence;do lean "$f.lean";done|diff -u lean.log -
for f in check cost coherence spin;do python "$f.py"|diff -u "$f.log" -;done
python echo.py|diff -u echo.csv -
python totals.py|diff -u totals.log -
echo "Verified timing and phase costs, bidirectional packet budget and decoherence upper bounds"
