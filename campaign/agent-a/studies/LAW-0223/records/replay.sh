#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 null.sha256
bash compile.sh | diff -u Past.log -
python check.py | diff -u check.log -
echo 'Verified finite past-only attacks on marked windows and full null profile'
