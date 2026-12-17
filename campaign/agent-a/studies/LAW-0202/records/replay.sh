#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python test.py|diff -u results.log -
python test.py closure|diff -u closure.log -
echo 'Verified conditional moving versus rest interference on eight masks'
