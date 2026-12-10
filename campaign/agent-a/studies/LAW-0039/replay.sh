#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 --version
python3 scan.py
python3 histories.py
sha256sum -c CLASS_SHA256
python3 traces.py
python3 audit.py
python3 solver.py
lean --version
lean Lock.lean
python3 figure.py
sha256sum -c SHA256SUMS
