#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256
lean --version
lean Fan.lean
python verify.py
python cut.py
