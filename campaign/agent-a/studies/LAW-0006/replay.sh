#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c upstream.sha256
python3 extract.py
python3 predict.py
python3 instrument.py
python3 score.py
python3 figure.py
sha256sum -c replay.sha256
