#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python matter.py | diff -u matter.log -
echo 'Verified low-transfer binding, bulk pressure and free neutron exchange'
