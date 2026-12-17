#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256
lean Endpoint.lean | diff -u Endpoint.log -
python check.py | diff -u check.log -
echo 'Verified endpoint energy, success and noise controls'
