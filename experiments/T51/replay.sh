#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 replay.py
