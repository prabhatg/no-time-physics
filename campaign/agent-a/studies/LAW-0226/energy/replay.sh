#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 work.sha256 qei.sha256
python audit.py | diff -u audit.log -
echo 'Verified complete-ray, switched vacuum, work and audit checks'
