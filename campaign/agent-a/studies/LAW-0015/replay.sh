#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 event_meter.py pilot
python3 predict.py
python3 event_meter.py acquire
python3 score.py
