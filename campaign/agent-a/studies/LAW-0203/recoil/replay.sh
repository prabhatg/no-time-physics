#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Edge.lean | diff -u lean.log -
for script in star sea checks fit radial dressed;do
    python "$script.py" | diff -u "$script.log" -
done
echo "Verified recoil, radiation supports, vacuum-subtracted spin terms, radial and speed tests"
