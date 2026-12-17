#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c plan.sha256
python search.py |diff -u results.log -
echo 'PQ texture checks passed'
