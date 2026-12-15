#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
python trace.py | diff -u trace.log -
echo 'VERIFIED spacetime volume versus spatial volume checks'
