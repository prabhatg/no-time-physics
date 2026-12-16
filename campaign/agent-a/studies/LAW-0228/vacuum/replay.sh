#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 endpoint.sha256
python guard.py | diff -u guard.log -
echo 'Verified two positive regulators, joint guard and endpoint discriminator'
