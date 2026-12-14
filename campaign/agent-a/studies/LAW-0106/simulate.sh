#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c locked.sha256 bath.sha256
( python shells.py >shells.log && python limits.py >limits.log && python reshape.py >reshape.log ) & ray=$!
( python hierarchy.py >hierarchy.log && python positive.py >positive.log ) & gas=$!
( python assembly.py >assembly.log && python force.py >force.log && python coherence.py >coherence.log ) & branches=$!
python detector.py >detector.log
python currents.py >currents.log
wait "$ray"
wait "$gas"
wait "$branches"
