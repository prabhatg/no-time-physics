#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Budget.lean | diff -u lean.log -
for name in guard upper lower; do
    python "$name.py" | diff -u "$name.log" -
done
echo "Verified positive spectral envelope and open-channel rivals"
