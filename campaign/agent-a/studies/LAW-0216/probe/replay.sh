#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Probe.lean | diff -u probe.log -
python test.py | diff -u test.log -
echo 'Verified intervention bounds, common-lattice ratio obstruction, numerical fringes and three-hop imbalance'
