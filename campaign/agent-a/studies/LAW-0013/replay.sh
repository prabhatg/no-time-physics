#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 commission.py
python3 predict.py
python3 exact.py
python3 instrument.py
python3 score.py
python3 figure.py
sha256sum -c replay.sha256
