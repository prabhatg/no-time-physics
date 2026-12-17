#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --check --quiet design.sha256 inputs.sha256
python -B check.py | diff -u check.log -
python -B transport.py | diff -u transport.log -
