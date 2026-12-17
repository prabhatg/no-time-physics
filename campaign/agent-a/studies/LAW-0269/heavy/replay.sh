#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c design.sha256
python3 rate.py | diff -u rate.log -
python3 cert.py | diff -u cert.log -
sha256sum -c soft.sha256
python3 stress.py | diff -u stress.log -
