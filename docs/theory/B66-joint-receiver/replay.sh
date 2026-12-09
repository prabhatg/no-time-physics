#!/bin/sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
python3 joint.py forecast
python3 joint.py measure
python3 algebra.py > algebra-result.txt
