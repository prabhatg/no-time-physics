#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Boost.lean | diff -u Boost.log -
for n in band guards; do python "$n.py" | diff -u "$n.log" - ; done
echo 'Verified finite boost-invariant mark law, switched response, Ward and count controls'
