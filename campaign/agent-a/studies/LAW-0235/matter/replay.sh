#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256
python probes.py | diff -u probes.log -
echo 'Verified electromagnetic and chiral flow tests, common cone and charge families'
