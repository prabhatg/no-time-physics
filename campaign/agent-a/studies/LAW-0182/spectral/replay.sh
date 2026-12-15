#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c freeze.sha256
lean Ledger.lean | diff -u lean.log -
for src in moments guards; do
    python3 -B "$src.py" | diff -u "$src.log" -
done
echo "Spectral checks reproduced"
