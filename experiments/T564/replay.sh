#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B research.py score
