#!/usr/bin/env bash
# Re-run LAW-0339 numerics in a kept directory and compare every .dat/.log numerically (rel 1e-6, abs 1e-9)
set -uo pipefail
S=/home/claude/scratch/w720/campaign/agent-a/studies/LAW-0339
d=/home/claude/scratch/b0339/rerun
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cp $S/*.py $S/*.cpp "$d/"
(cd "$d"; for s in sjclock sjclock_null; do python "$s.py" > "$s.log"; done) &
(cd "$d"; for s in sjorders conformal clock; do python "$s.py" > "$s.log"; done) &
(cd "$d"; for s in species audit physical records gauge feedback remote scaling refine sj sjarb; do python "$s.py" > "$s.log"; done) &
wait
python3 /home/claude/scratch/b0339/numcmp.py $S $d
