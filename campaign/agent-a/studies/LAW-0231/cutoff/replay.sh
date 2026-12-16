#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c scalar-plan.sha256
python scalar.py | diff -u scalar.log -
python unit.py | diff -u unit.log -
echo 'Verified inelastic spin-two widths and Born bounds'
