#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 --version
python3 sweep.py
sha256sum -c CLASS_SHA256
python3 audit.py
python3 witness.py
python3 cycles.py
python3 solver.py
lean --version
lean Balance.lean
python3 figure.py
sha256sum -c SHA256SUMS
