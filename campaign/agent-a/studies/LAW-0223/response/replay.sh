#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c freeze.sha256 mesh.sha256 moments.sha256 neutral.sha256
lean Relay.lean | diff -u Relay.log -
python check.py | diff -u check.log -
echo 'Verified equilibrium separation, spin-two cuts and joint thermal-current moments'
