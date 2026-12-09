#!/bin/sh
set -eu
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
python3 -B check_pair.py
exec python3 -B run.py
