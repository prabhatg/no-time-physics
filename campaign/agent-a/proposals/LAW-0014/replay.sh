#!/bin/sh
set -eu
cd "$(dirname "$0")"
python plan.py
python figure.py
