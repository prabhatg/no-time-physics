#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c frozen.sha256
python run.py
sha256sum -c manifest.sha256
