set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g++ -std=c++17 -O3 -ffp-contract=off evolve.cpp -o evolve
python - "$@" <<'PY' | xargs -P "${WORKERS:-6}" -n9 ./evolve
from cases import cases
import sys
for d in sys.argv[1:]:
    for name,row in cases.items():
        print(name+d,d,*row)
PY
