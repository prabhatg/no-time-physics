#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 driver.py forecast
python3 driver.py observe
python3 score.py
python3 formal.py
python3 phase/forecast.py
python3 phase/observe.py
python3 phase/score.py
