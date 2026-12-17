#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
sha256sum --quiet -c design.sha256 extension.sha256 followup.sha256
python -B test.py | diff -u test.log -
echo 'Higgs spectral and mixed response checks passed'
