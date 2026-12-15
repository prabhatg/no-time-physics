#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c plan.sha256
lean Probe.lean |diff -u lean.log -
python guards.py |diff -u guards.log -
python check.py |diff -u check.log -
echo 'Verified adaptive support, plaquette products and compact tube control'
