#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 past.sha256
lean Reader.lean | diff -u Reader.log -
python verify.py | diff -u verify.log -
echo 'Verified finite scale reader, dyadic errors and visibility rival'
