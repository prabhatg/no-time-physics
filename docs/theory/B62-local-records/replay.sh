#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 pilots.py
python3 witness.py
python3 identities.py
python3 run.py forecast
python3 run.py held
python3 run.py reconstruct
python3 score.py
python3 precision.py
python3 figure.py
sha256sum -c numerical.sha256
