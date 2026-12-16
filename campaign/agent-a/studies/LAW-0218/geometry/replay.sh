#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 control.sha256 jump.sha256
lean Null.lean | diff -u Null.log -
python check.py | diff -u check.log -
echo 'Verified null carrier stabilizers, shrinking hits, line moments and path controls'
