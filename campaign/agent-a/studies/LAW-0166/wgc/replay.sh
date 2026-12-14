#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c protocol.sha256 additional.sha256
python3 -B test.py | diff -u test.log -
