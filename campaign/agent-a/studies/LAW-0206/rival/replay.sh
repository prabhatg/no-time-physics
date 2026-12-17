#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
sha256sum --quiet -c static.sha256
lean Separation.lean | diff -u lean.log -
for name in guard exact split detector static; do
    python "$name.py" | diff -u "$name.log" -
done
echo "Verified positive spectral rivals, uniform spacelike and inclusive controls, line readout and force"
