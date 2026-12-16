#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python guard.py | diff -u guard.log -
lean Charge.lean | diff -u lean.log -
python shear.py | diff -u shear.log -
echo "Verified light threshold, paired shear and photon controls"
