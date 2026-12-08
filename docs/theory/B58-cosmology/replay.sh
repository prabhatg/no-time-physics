#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 sky.py short
python3 forecast.py
python3 sky.py held
python3 score.py
python3 diagnostics.py
python3 figure.py
sha256sum -c numerical.sha256
