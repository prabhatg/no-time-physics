#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum --check --quiet freeze.sha256
lean Fano.lean | diff -u Fano.log -
python check.py | diff -u check.log -
echo 'Fano proofs and count-variance checks reproduced'
