#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python fit.py | diff -u fit.log -
echo 'Verified band obstruction and four-site rival'
