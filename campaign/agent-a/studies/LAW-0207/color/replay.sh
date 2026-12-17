#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c equal.sha256
lean Parity.lean|diff -u lean.log -
for f in bounds heritage center twist order;do python "$f.py"|diff -u "$f.log" -;done
echo 'Verified Casimir, parity twists, fixed-parity lines, center gauge and triple correlations, 132 orders'
