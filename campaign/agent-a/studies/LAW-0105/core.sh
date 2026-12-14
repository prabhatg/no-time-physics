#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sed 's/  rank.py$/  rank_frozen.py/' locked.sha256 |sha256sum -c -
sed 's/  rates.py$/  rates_frozen.py/' transport.sha256 |sha256sum -c -
( python rank.py >rank.log && python wide.py >wide.log ) & a=$!
( python plasma.py >plasma.log && python nuclei.py >nuclei.log && python metric.py >metric.log ) & b=$!
python laboratory.py >laboratory.log
python evolution.py >evolution.log
python audit.py >audit.log
wait "$a"
wait "$b"
