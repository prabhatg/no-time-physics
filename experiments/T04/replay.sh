#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c frozen.sha256
OPENBLAS_NUM_THREADS=1 python run.py
sha256sum -c manifest.sha256
