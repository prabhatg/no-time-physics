set -euo pipefail
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g++ -O3 -ffp-contract=off -std=c++17 -fPIC -shared -o step.so step.cpp
( echo "1 448"; for i in {0..13}; do echo "$i 320"; done ) | xargs -P "${WORKERS:-5}" -n2 python finite.py
