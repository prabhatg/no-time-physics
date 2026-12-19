#!/usr/bin/env bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python area.py >area.log &
a=$!
python band.py >band.dat &
b=$!
python probes.py >probes.log
python count.py >count.log
python wave.py >wave.log
python ep.py >ep.log
python optics.py >optics.log
python massive.py >massive.dat
python sky.py >sky.log
if [[ -n "${PP_COV:-}" ]];then
  python sky-full.py "$PP_COV" >sky-full.log
fi
wait "$a"; wait "$b"
python band_stats.py >band.log
