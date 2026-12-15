#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256 test.sha256
python test.py | diff -u test.log -
"${LEAN:-lean}" Ledger.lean | diff -u Ledger.log -
echo 'species audit OK'
