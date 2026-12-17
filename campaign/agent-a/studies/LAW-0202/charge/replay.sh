#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
lean Perimeter.lean|diff -u lean.log -
python verify.py|diff -u verify.log -
python scores.py|diff -u scores.csv -
python window.py|diff -u window.csv -
echo 'Verified common perimeter, scalar cost beyond the static subtraction and finite momentum ratios'
