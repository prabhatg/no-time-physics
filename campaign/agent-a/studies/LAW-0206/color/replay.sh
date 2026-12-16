#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE PYTHONPATH
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c transport.sha256
lean Twist.lean|diff -u lean.log -
python tests.py | diff -u tests.log -
python controls.py | diff -u controls.log -
python twist.py | diff -u twist.log -
python loops.py | diff -u loops.log -
echo 'Verified color twists, Berry sign, Fock and symmetry controls, center loops and all 132 Poisson orders'
