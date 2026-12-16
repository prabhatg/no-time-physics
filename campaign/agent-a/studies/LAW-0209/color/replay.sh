#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Mirror.lean | diff -u lean.log -
for f in bounds heritage flux flow remaining slots;do python "$f.py" | diff -u "$f.log" -;done
echo 'Verified full-flux spectral budgets, silent pole, six-cover-path flows, cuts and slots'
