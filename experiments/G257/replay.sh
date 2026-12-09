#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
python3 run.py meters
python3 run.py forecast
python3 run.py score
