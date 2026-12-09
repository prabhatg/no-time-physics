#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
sha256sum -c inputs.sha256
python3 -B review.py > readings.json
