#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Lift.lean | diff -u lean.log -
python cutoff.py | diff -u cutoff.log -
echo 'Verified lifted null classification steps, nearest-ray shear and coefficient controls'
