#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
python3 analyze.py
python3 figure.py
sha256sum -c outputs.sha256
