#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256
python invert.py | diff -u invert.log -
python pair.py | diff -u pair.log -
echo "Sign inference, data inversion and pair envelope passed"
