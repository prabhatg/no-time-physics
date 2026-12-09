#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 forecast.py
python3 observe.py
python3 score.py
python3 formal.py
