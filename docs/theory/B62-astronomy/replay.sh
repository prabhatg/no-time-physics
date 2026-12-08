#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 analysis.py
python3 cmb.py
python3 figure.py
sha256sum -c numerical.sha256
