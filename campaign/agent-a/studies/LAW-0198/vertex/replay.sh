#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Link.lean | diff -u lean.log -
python guard.py | diff -u guard.log -
python predict.py currents | diff -u currents.csv -
python predict.py logs | diff -u logs.csv -
python verify.py | diff -u verify.log -
echo 'Vertex review verified'
