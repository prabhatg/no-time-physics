#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE PYTHONPATH
sha256sum --quiet -c freeze.sha256
sha256sum --quiet -c extension.sha256
lean Modes.lean | diff -u lean.log -
python algebra.py | diff -u algebra.log -
python score.py | diff -u data.log -
python bound.py | diff -u bound.log -
echo "Verified charged poles, vacuum compensators and nine stress polarizations"
