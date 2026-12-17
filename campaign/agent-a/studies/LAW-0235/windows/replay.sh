#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 extension.sha256
python windows.py | diff -u windows.log -
python orbit.py | diff -u orbit.log -
echo 'Verified conditional inverse-square windows, Fisher and prior volumes'
