#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 --version
python3 run.py
python3 audit.py
python3 reference.py
python3 solver.py
lean --version
lean Memory.lean
python3 signs.py "${1:-../../../..}"
python3 figure.py
sha256sum -c SHA256SUMS
