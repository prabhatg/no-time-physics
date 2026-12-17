#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH=.. PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256
lean Small.lean | diff -u lean.log -
python verify.py | diff -u verify.log -
python uniform.py | diff -u uniform.log -
python heat.py | diff -u heat.log -
