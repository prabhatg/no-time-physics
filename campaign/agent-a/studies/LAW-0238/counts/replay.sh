#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c extra.sha256 tight.sha256
# Restore one blank line space present when the plan was frozen.
sed "4s/^$/ /" plan.md | sha256sum | cut -d" " -f1 | diff -u <(cut -d" " -f1 freeze.sha256) -
python bridge.py | diff -u bridge.log -
echo 'Verified conditional order counts, visibility attacks and causal restriction'
