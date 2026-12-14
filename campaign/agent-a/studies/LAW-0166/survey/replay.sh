#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c protocol.sha256
python3 -B compare.py | diff -u compare.log -
python3 -B ident.py | diff -u ident.log -
