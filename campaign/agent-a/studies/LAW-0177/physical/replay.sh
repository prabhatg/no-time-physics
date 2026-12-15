#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c freeze.sha256 transfer.sha256 parity.sha256
lean --version
lean Audit.lean
python support.py
python witness.py 1
python witness.py 10
python parity.py
