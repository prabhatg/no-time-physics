#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python calibrate.py|diff -u calibrate.log -
python work.py|diff -u work.log -
echo 'Verified static work, plateau bounds, Watson value and axial forces'
