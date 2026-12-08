#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 forecast.py
python3 device.py
python3 bounds.py
python3 score.py
python3 refinement.py
python3 energy_transport.py
python3 figure.py
sha256sum -c numerical.sha256
