#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c design.sha256
python -B cross.py | diff -u cross.log -
echo 'Decoupling brackets, crossing signs and entropy contributions passed'
