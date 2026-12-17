#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
sha256sum --quiet -c design.sha256 response.sha256
python -B calculate.py | diff -u checks.log -
echo 'Frame and counterterm comparisons passed'
