#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c plan.sha256
python free.py | diff -u free.log -
echo 'Verified radial aperture, free drift and payload budget'
