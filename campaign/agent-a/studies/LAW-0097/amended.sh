set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python restore.py
g++ -std=c++17 -O3 -ffp-contract=off variant.cpp -o variant
python - <<'PY' | xargs -P "${WORKERS:-6}" -n10 ./variant
from cases import cases
for M in [.5,2,4]:
    for l in [40,80]:
        print('mass'+str(M)+'_'+str(l),l,*cases['unlike'],M)
PY
