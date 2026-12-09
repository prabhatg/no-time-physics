#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 driver.py forecast
python3 driver.py observe
python3 score.py
