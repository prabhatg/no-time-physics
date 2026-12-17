#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c plan.sha256
python verify.py |diff -u checks.log -
echo 'Charged-chain challenge passed'
