#!/bin/sh
set -eu
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
exec python3 -B run.py
