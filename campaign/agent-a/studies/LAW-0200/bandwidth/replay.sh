#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
lean Tangent.lean | diff -u lean.log -
python bound.py |diff -u bound.log -
python verify.py | diff -u verify.log -
echo 'Verified positive contact replacement bound and mass tests'
