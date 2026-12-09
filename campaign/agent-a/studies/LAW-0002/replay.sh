#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 forecast.py
python3 apparatus.py
python3 score.py
