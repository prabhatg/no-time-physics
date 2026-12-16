#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256 follow.sha256
lean Turn.lean | diff -u Turn.log -
python verify.py | diff -u verify.log -
echo 'Verified turn, cross ratio, three- and four-hop gates and continuum fractions'
