#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c protocol.sha256
python3 instrument.py
python3 enclosed.py
