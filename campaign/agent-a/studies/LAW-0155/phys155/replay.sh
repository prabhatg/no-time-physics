#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c freeze.sha256
python -B probe.py | diff -u probe.log -
lean Channel.lean | diff -u Channel.log -
