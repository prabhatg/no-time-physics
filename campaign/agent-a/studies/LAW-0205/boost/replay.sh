#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Charge.lean|diff -u lean.log -
for name in algebra band bounds rotation; do
 python "$name.py"|diff -u "$name.log" -
done
echo 'Verified even boost trace, negative-band seagull, odd spectator, dual exclusion and rotation slopes'
