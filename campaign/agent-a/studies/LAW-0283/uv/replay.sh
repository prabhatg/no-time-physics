#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256 extra.sha256
python -B test.py | diff -u test.log -
echo 'TT exchange disk, induced Einstein bound and count projection passed'
